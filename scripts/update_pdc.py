#!/usr/bin/env vpython3
# Copyright 2026 The ChromiumOS Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

"""Update PDC firmware on an Android Desktop DUT via AP BIOS CBFS swap.

Usage examples:
  update_pdc.py -i candidate_pdc.bin              # RW-only (default, safe)
  update_pdc.py -i candidate_pdc.bin -m RW        # RW-only (--wp=1)
  update_pdc.py -i candidate_pdc.bin -m RO+RW     # RO+RW (--wp=0)
  update_pdc.py -i candidate_pdc.bin -s SERIAL    # Target specific ADB device
"""

import argparse
import dataclasses
import logging
from pathlib import Path
import re
import shlex
import subprocess
import sys
import time

from pdclib import apfw_image
from pdclib import common
from pdclib import fw_ver
from pdclib import pdc_image


REMOTE_ORIG_BIOS = "/data/local/tmp/apbios_orig.bin"
REMOTE_CANDIDATE_BLOB = "/data/local/tmp/candidate_pdc.bin"
REMOTE_CANDIDATE_BIOS = "/data/local/tmp/apbios_candidate.bin"
DEFAULT_KEYSET = "/vendor/etc/vboot/devkeys"
FLASH_TIMEOUT_S = 120.0

GBB_FLAG_DISABLE_AUXFW_SYNC = "VB2_GBB_FLAG_DISABLE_AUXFW_SOFTWARE_SYNC"
USB_PD_CHIP_INFO_FWUP_FLAG_NO_UPDATE = 1 << 0
VENDOR_DRIVER_PREFIXES = {
    fw_ver.PdcVendor.RTK: "rts54",
    fw_ver.PdcVendor.TI: "tps6699",
}


@dataclasses.dataclass(frozen=True)
class UpdateStrategy:
    """Flashing strategy controlling futility --wp and --quirks flags."""

    name: str
    wp: int
    quirks: str


# RW-only update keeps RO intact so the DUT remains recoverable on failure.
STRATEGY_RW_ONLY = UpdateStrategy(
    name="RW",
    wp=1,
    quirks="no_check_platform",
)
# Full RO+RW update (preserve_me=2 keeps the Intel ME region intact).
STRATEGY_RO_RW = UpdateStrategy(
    name="RO+RW",
    wp=0,
    quirks="preserve_me=2,no_check_platform",
)

MODE_MAP = {
    "RW": STRATEGY_RW_ONLY,
    "RO+RW": STRATEGY_RO_RW,
}


class AdbClient:
    """Minimal stdlib wrapper around the adb CLI.

    Attributes:
        DEFAULT_TIMEOUT_S: Timeout in seconds for standard ADB commands.
        BOOT_TIMEOUT_S: Timeout in seconds for reboot + multi-PDC Depthcharge
            sync + Android boot.
        ROOT_RETRIES: Maximum attempts to obtain adb root access.
        POLL_INTERVAL_S: Delay in seconds between reboot/root poll attempts.
        base_cmd: Base adb command prefix (including optional -s <serial>).
    """

    DEFAULT_TIMEOUT_S = 20.0
    BOOT_TIMEOUT_S = 480.0
    ROOT_RETRIES = 3
    POLL_INTERVAL_S = 2.0

    def __init__(self, serial: str | None = None):
        self.base_cmd = ["adb"]
        if serial:
            self.base_cmd.extend(["-s", serial])

    def _run(
        self,
        args: list[str],
        *,
        check: bool = True,
        timeout: float | None = None,
    ) -> subprocess.CompletedProcess[str]:
        """Runs an adb subcommand with a timeout."""
        cmd = [*self.base_cmd, *args]
        effective_timeout = (
            self.DEFAULT_TIMEOUT_S if timeout is None else timeout
        )
        logging.debug(
            "Running (timeout=%.1fs): %s", effective_timeout, shlex.join(cmd)
        )
        try:
            res = subprocess.run(
                cmd,
                text=True,
                capture_output=True,
                check=False,
                timeout=effective_timeout,
            )
        except subprocess.TimeoutExpired as e:
            raise RuntimeError(
                f"adb command timed out after {effective_timeout:.1f}s: "
                f"{shlex.join(cmd)}"
            ) from e
        if check and res.returncode != 0:
            raise RuntimeError(
                f"adb failed (rc={res.returncode}): {shlex.join(cmd)}\n"
                f"stdout: {res.stdout.strip()}\n"
                f"stderr: {res.stderr.strip()}"
            )
        return res

    def wait_for_device(self, timeout: float | None = None) -> None:
        """Waits until the DUT is online over ADB."""
        self._run(
            ["wait-for-device"],
            timeout=self.BOOT_TIMEOUT_S if timeout is None else timeout,
        )

    def shell(
        self,
        args: list[str],
        *,
        check: bool = True,
        timeout: float | None = None,
    ) -> str:
        """Runs a shell command on the DUT and returns stripped stdout."""
        return self._run(
            ["shell", shlex.join(args)], check=check, timeout=timeout
        ).stdout.strip()

    def push(
        self,
        local_path: Path,
        remote_path: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """Pushes a local file to the DUT."""
        self._run(["push", str(local_path), remote_path], timeout=timeout)

    def _ensure_root(
        self, wait_timeout: float | None = None
    ) -> tuple[bool, str]:
        """Runs adb root and waits for adbd restart if needed."""
        res = self._run(["root"], check=False)
        if res.returncode != 0:
            return False, res.stderr.strip() or res.stdout.strip()
        output = f"{res.stdout}\n{res.stderr}".lower()
        if "restarting adbd" in output:
            # Give adbd a moment to drop before wait-for-device checks online.
            time.sleep(self.POLL_INTERVAL_S)
        self.wait_for_device(timeout=wait_timeout)
        return True, ""

    def root_and_wait(self, retries: int = ROOT_RETRIES) -> None:
        """Ensures adb root access and waits for the DUT to be online."""
        self.wait_for_device()
        for attempt in range(1, retries + 1):
            try:
                ok, err = self._ensure_root()
                if ok:
                    return
            except RuntimeError as e:
                err = str(e)
            if attempt == retries:
                raise RuntimeError(f"adb root failed: {err}")
            logging.warning(
                "adb root failed (attempt %d/%d); retrying...",
                attempt,
                retries,
            )
            time.sleep(self.POLL_INTERVAL_S)
            self.wait_for_device()

    def _get_boot_id(self) -> str:
        """Reads the kernel boot_id UUID from the DUT."""
        try:
            res = self._run(
                ["shell", "cat /proc/sys/kernel/random/boot_id"], check=False
            )
        except RuntimeError:
            return ""
        return res.stdout.strip() if res.returncode == 0 else ""

    def reboot_and_wait(self) -> float:
        """Reboots the DUT and waits for a new boot_id with adb root."""
        old_boot_id = self._get_boot_id()
        if not old_boot_id:
            raise RuntimeError("Failed to read pre-reboot boot_id from DUT.")

        start = time.monotonic()
        try:
            self._run(["reboot"])
        except RuntimeError as e:
            if not isinstance(e.__cause__, subprocess.TimeoutExpired):
                raise
            logging.warning(
                "adb reboot timed out (DUT may have already disconnected); "
                "waiting for new boot_id..."
            )

        deadline = start + self.BOOT_TIMEOUT_S
        while (remaining := deadline - time.monotonic()) > 0:
            time.sleep(self.POLL_INTERVAL_S)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            try:
                self.wait_for_device(timeout=remaining)
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    break
                ok, _ = self._ensure_root(wait_timeout=remaining)
                if not ok:
                    continue
            except RuntimeError:
                continue
            new_boot_id = self._get_boot_id()
            if new_boot_id and new_boot_id != old_boot_id:
                logging.debug(
                    "Confirmed reboot: boot_id %s -> %s",
                    old_boot_id,
                    new_boot_id,
                )
                return time.monotonic() - start

        raise RuntimeError(
            f"DUT did not reboot within {self.BOOT_TIMEOUT_S:.1f}s "
            f"(boot_id unchanged: {old_boot_id})."
        )


def _project_match_token(project_name: str) -> str:
    """Returns a case-sensitive rev-0 matching token for a PDC project name."""
    # Unified 8-char project names (e.g. GOOG0Q51) map to rev-0 CBFS slot
    # names (GOOG0Q01) while preserving config ID (base-62, case-sensitive)
    # and variant.
    return (
        common.ConfigName(project_name).get_revision_zero_string()
        if len(project_name) == 8
        else project_name
    )


def normalize_cbfs_name(name: str) -> str:
    """Normalizes a user-provided CBFS PDC entry name to end with .bin."""
    base = name.removesuffix(".bin").removesuffix(".hash")
    if not base:
        raise ValueError(f"Invalid CBFS PDC name: {name!r}")
    return f"{base}.bin"


def parse_pdchipinfo_version(
    fields: dict[str, str],
) -> tuple[int, int, int] | None:
    """Parses (major, minor, patch) from ectool pdchipinfo fields."""
    raw_dec = fields.get("fw_version_dec", "")
    if raw_dec and raw_dec.upper() != "UNSUPPORTED":
        parts = raw_dec.split(".")
        if len(parts) >= 3:
            try:
                return (int(parts[-3]), int(parts[-2]), int(parts[-1]))
            except ValueError:
                pass

    raw_hex = fields.get("fw_version") or fields.get("fw_version_number", "")
    if raw_hex and raw_hex.upper() != "UNSUPPORTED":
        try:
            val = int(raw_hex, 16)
            return ((val >> 16) & 0xFF, (val >> 8) & 0xFF, val & 0xFF)
        except ValueError:
            pass

    return None


def _is_port_no_update(fields: dict[str, str]) -> bool:
    """Returns True if fw_update_flags marks this port as no-fw-update."""
    raw_flags = fields.get("fw_update_flags", "")
    if not raw_flags or raw_flags.upper() == "UNSUPPORTED":
        return False
    try:
        return bool(int(raw_flags, 0) & USB_PD_CHIP_INFO_FWUP_FLAG_NO_UPDATE)
    except ValueError:
        return False


def verify_post_update_version(
    cand_ver: fw_ver.PdcFwVer,
    post_info: dict[int, dict[str, str]],
) -> None:
    """Verifies post-reboot pdchipinfo on matching port(s) matches cand_ver."""
    expected_tuple = cand_ver.as_tuple()
    cand_token = (
        _project_match_token(cand_ver.project_name)
        if cand_ver.project_name
        else None
    )
    vendor_prefix = VENDOR_DRIVER_PREFIXES.get(cand_ver.vendor)

    checked_ports: list[int] = []
    mismatches: list[str] = []

    for port, fields in post_info.items():
        if _is_port_no_update(fields):
            logging.debug(
                "Skipping post-update verification on Port %d (NO_UPDATE).",
                port,
            )
            continue

        live_proj = fields.get("fw_name_str", "")
        if live_proj.upper() == "UNSUPPORTED":
            live_proj = ""

        if cand_token and live_proj:
            if _project_match_token(live_proj) != cand_token:
                continue
        elif vendor_prefix:
            driver = fields.get("driver_name", "").lower()
            if (
                driver
                and driver != "unsupported"
                and vendor_prefix not in driver
            ):
                continue

        checked_ports.append(port)
        live_ver = parse_pdchipinfo_version(fields)
        ver_ok = live_ver == expected_tuple
        proj_ok = (
            not cand_ver.project_name or live_proj == cand_ver.project_name
        )
        if not (ver_ok and proj_ok):
            live_ver_str = (
                f"{live_ver[0]}.{live_ver[1]}.{live_ver[2]}"
                if live_ver is not None
                else "?"
            )
            mismatches.append(
                f"Port {port}: got {live_ver_str} ({live_proj or '?'})"
            )

    if not checked_ports:
        raise RuntimeError(
            "Post-update PDC verification failed: no updatable port matched "
            f"{cand_ver}."
        )
    if mismatches:
        raise RuntimeError(
            f"Post-update PDC verification failed (expected {cand_ver}): "
            + "; ".join(mismatches)
        )

    ports_str = ", ".join(str(p) for p in checked_ports)
    logging.info(
        "Verified post-update PDC firmware on port(s) %s: %s",
        ports_str,
        cand_ver,
    )


def log_pdchipinfos(adb: AdbClient, label: str) -> dict[int, dict[str, str]]:
    """Queries and logs ectool pdchipinfo for all discovered ports."""

    def get_typec_ports() -> list[int]:
        """Discovers Type-C port numbers from /sys/class/typec."""
        out = adb.shell(["ls", "/sys/class/typec"])
        return sorted(
            int(m.group(1))
            for entry in out.split()
            if (m := re.fullmatch(r"port(\d+)", entry))
        )

    ports = get_typec_ports()
    results: dict[int, dict[str, str]] = {}
    for port in ports:
        out = adb.shell(["ectool", "pdchipinfo", str(port)])
        fields: dict[str, str] = {}
        for line in out.splitlines():
            if ":" in line:
                key, val = [part.strip() for part in line.split(":", 1)]
                fields[key] = val.strip("'\" \x00")
        results[port] = fields
        logging.info(
            "[%s] Port %d: driver=%s fw=%s ver=%s dec=%s fw_update_flags=%s",
            label,
            port,
            fields.get("driver_name", "?"),
            fields.get("fw_name_str", "?"),
            fields.get("fw_version_number") or fields.get("fw_version", "?"),
            fields.get("fw_version_dec", "?"),
            fields.get("fw_update_flags", "?"),
        )
    return results


def check_gbb_auxfw_sync(adb: AdbClient) -> None:
    """Warns if GBB flags disable Depthcharge auxfw software sync."""
    try:
        out = adb.shell(
            ["futility", "gbb", "--get", "--flash", "--flags", "-e"],
            timeout=FLASH_TIMEOUT_S,
        )
    except RuntimeError as e:
        logging.warning("Could not read GBB flags: %s", e)
        return
    if GBB_FLAG_DISABLE_AUXFW_SYNC in out:
        logging.warning(
            "GBB flag %s is set! Depthcharge will skip PDC sync on reboot.",
            GBB_FLAG_DISABLE_AUXFW_SYNC,
        )


class AdbCbfsTool(apfw_image.CbfsTool):
    """CbfsTool subclass that proxies cbfstool commands to a DUT via ADB."""

    def __init__(self, adb: AdbClient):
        self.adb = adb
        super().__init__()

    def _locate_cbfstool(self, user_provided_path: Path | None) -> Path:
        """Uses the on-DUT cbfstool binary in PATH."""
        return user_provided_path or Path("cbfstool")

    def _check_file_exists(self, path: Path) -> None:
        """Verifies that a remote path exists on the DUT."""
        try:
            self.adb.shell(["test", "-e", str(path)])
        except RuntimeError as e:
            raise FileNotFoundError(str(path)) from e

    def _execute_cbfstool_command(self, cmd: list[str]) -> str:
        """Executes cbfstool on the DUT via ADB shell."""
        return self.adb.shell(["cbfstool", *cmd])


def validate_candidate_image(image_path: Path) -> fw_ver.PdcFwVer:
    """Validates a candidate PDC binary locally and returns its PdcFwVer."""
    ver = pdc_image.parse_pdc_fw_image(image_path)
    if ver.series == fw_ver.PdcFwSeries.CONFIG_ONLY:
        raise ValueError(
            f"Candidate image {image_path} is a config-only fragment "
            f"({ver}), not a full PDC firmware binary."
        )
    return ver


def detect_cbfs_pdc_entry(
    adb: AdbClient, image_path: str, project_name: str | None
) -> str:
    """Auto-detects the PDC CBFS .bin entry in FW_MAIN_A by project name."""
    if not project_name:
        raise RuntimeError(
            "Candidate PDC image has no project name; pass --cbfs-name "
            "explicitly."
        )

    cbfstool = AdbCbfsTool(adb)
    files = [
        entry["name"]
        for entry in cbfstool.list_contents(Path(image_path), "FW_MAIN_A")
        if entry["name"] and not entry["name"].startswith("(")
    ]

    file_set = set(files)
    token = _project_match_token(project_name)

    candidates = [
        name
        for name in files
        if name.endswith(".bin")
        and f"{name.removesuffix('.bin')}.hash" in file_set
        and name.lower().startswith(apfw_image.PDC_CBFS_PREFIXES)
        and token in name
    ]

    if len(candidates) != 1:
        raise RuntimeError(
            "Could not uniquely detect PDC CBFS entry in FW_MAIN_A for "
            f"project {project_name} (token={token}, candidates={candidates}). "
            "Pass --cbfs-name explicitly."
        )
    return candidates[0]


def build_futility_update_args(
    image_path: str, strategy: UpdateStrategy
) -> list[str]:
    """Builds the futility update CLI argument list for the given strategy."""
    return [
        "futility",
        "update",
        "--mode=recovery",
        f"--wp={strategy.wp}",
        "--force",
        f"--quirks={strategy.quirks}",
        "-i",
        image_path,
    ]


def flash_ap_bios(
    adb: AdbClient, image_path: str, strategy: UpdateStrategy
) -> None:
    """Flashes AP BIOS image on DUT using the selected RW-only or RO+RW mode."""
    args = build_futility_update_args(image_path, strategy)
    logging.info("Flashing AP BIOS (%s): %s", strategy.name, shlex.join(args))
    adb.shell(args, timeout=FLASH_TIMEOUT_S)


def log_cbmem_pdc_lines(adb: AdbClient, tag: str) -> None:
    """Logs Depthcharge/coreboot PDC/auxfw lines from cbmem -1."""
    try:
        out = adb.shell(["cbmem", "-1"])
    except RuntimeError:
        return
    keywords = tuple(
        kw
        for kw in ("pdc", "auxfw", *apfw_image.PDC_CBFS_PREFIXES, tag.lower())
        if kw
    )
    matched: list[str] = []
    for line in out.splitlines():
        stripped = line.strip()
        lower = stripped.lower()
        if any(kw in lower for kw in keywords):
            matched.append(stripped)
    if matched:
        logging.info("cbmem -1 PDC/auxfw lines:\n%s", "\n".join(matched))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parses command-line arguments."""
    parser = argparse.ArgumentParser(
        description=(
            "Update PDC firmware on an Android Desktop DUT via CBFS swap."
        )
    )
    parser.add_argument(
        "-i",
        "--image",
        type=Path,
        required=True,
        help="Path to candidate PDC firmware binary (.bin) on host.",
    )
    parser.add_argument(
        "-m",
        "--mode",
        default="RW",
        type=str.upper,
        choices=sorted(MODE_MAP.keys()),
        help="Flash strategy: RW (default, --wp=1) or RO+RW (--wp=0).",
    )
    parser.add_argument(
        "-s",
        "--serial",
        default=None,
        help="ADB device serial (optional).",
    )
    parser.add_argument(
        "-k",
        "--keyset",
        default=DEFAULT_KEYSET,
        help=f"On-DUT vboot devkeys directory (default: {DEFAULT_KEYSET}).",
    )
    parser.add_argument(
        "--cbfs-name",
        default=None,
        help=(
            "Explicit CBFS PDC entry name, with or without .bin suffix "
            "(auto-detected from FW_MAIN_A if omitted)."
        ),
    )
    parser.add_argument(
        "--no-reboot",
        action="store_true",
        help="Skip rebooting the DUT after flashing.",
    )
    parser.add_argument(
        "--keep-files",
        action="store_true",
        help="Keep temporary AP BIOS and PDC files in /data/local/tmp on DUT.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable debug logging.",
    )
    return parser.parse_args(argv)


def _run_update(args: argparse.Namespace) -> int:
    """Executes the on-DUT PDC firmware update flow."""
    cand_ver = validate_candidate_image(args.image)
    logging.info("Candidate PDC image: %s", cand_ver)
    explicit_cbfs_name = (
        normalize_cbfs_name(args.cbfs_name)
        if args.cbfs_name is not None
        else None
    )

    strategy = MODE_MAP[args.mode]
    adb = AdbClient(serial=args.serial)

    adb.root_and_wait()
    check_gbb_auxfw_sync(adb)

    log_pdchipinfos(adb, "Baseline")

    try:
        logging.info("Reading active AP BIOS to %s...", REMOTE_ORIG_BIOS)
        adb.shell(
            ["futility", "read", REMOTE_ORIG_BIOS], timeout=FLASH_TIMEOUT_S
        )

        logging.info("Pushing %s -> %s...", args.image, REMOTE_CANDIDATE_BLOB)
        adb.push(args.image, REMOTE_CANDIDATE_BLOB)

        adb.shell(["cp", REMOTE_ORIG_BIOS, REMOTE_CANDIDATE_BIOS])

        cbfs_name = explicit_cbfs_name or detect_cbfs_pdc_entry(
            adb, REMOTE_ORIG_BIOS, cand_ver.project_name
        )
        logging.info("Using CBFS PDC entry: %s", cbfs_name)

        swap_args = [
            "futility",
            "swap_cbfs_file",
            "-i",
            REMOTE_CANDIDATE_BIOS,
            "--pdc",
            f"{cbfs_name}:{REMOTE_CANDIDATE_BLOB}",
        ]
        if args.keyset:
            swap_args.extend(["--keyset", args.keyset])
        logging.info("Swapping CBFS entry: %s", shlex.join(swap_args))
        adb.shell(swap_args, timeout=FLASH_TIMEOUT_S)

        orig_sha = adb.shell(["sha256sum", REMOTE_ORIG_BIOS]).split()[0]
        cand_sha = adb.shell(["sha256sum", REMOTE_CANDIDATE_BIOS]).split()[0]
        if orig_sha == cand_sha:
            logging.warning(
                "Candidate AP BIOS SHA-256 is identical to baseline (candidate "
                "PDC may already match existing firmware)."
            )

        flash_ap_bios(adb, REMOTE_CANDIDATE_BIOS, strategy)

        if args.no_reboot:
            logging.info("Skipping reboot (--no-reboot).")
            return 0

        logging.info("Rebooting DUT to activate candidate PDC...")
        elapsed = adb.reboot_and_wait()
        logging.info("Reboot + update completed in %.1fs", elapsed)
        log_cbmem_pdc_lines(adb, cbfs_name.removesuffix(".bin"))
        post_info = log_pdchipinfos(adb, "Post-update")
        verify_post_update_version(cand_ver, post_info)
    finally:
        if not args.keep_files:
            try:
                adb.shell(
                    [
                        "rm",
                        "-f",
                        REMOTE_ORIG_BIOS,
                        REMOTE_CANDIDATE_BLOB,
                        REMOTE_CANDIDATE_BIOS,
                    ]
                )
            except RuntimeError as e:
                logging.warning("Failed to clean up temporary files: %s", e)

    return 0


def main(argv: list[str] | None = None) -> int:
    """Main entry point."""
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)-8s: %(message)s",
    )

    if not args.image.is_file():
        logging.error("Image file not found: %s", args.image)
        return 1

    try:
        return _run_update(args)
    except (RuntimeError, FileNotFoundError, ValueError) as e:
        if args.verbose:
            logging.exception("PDC update failed")
        else:
            logging.error("%s", e)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
