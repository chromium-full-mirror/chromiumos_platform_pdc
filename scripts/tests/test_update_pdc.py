# Copyright 2026 The ChromiumOS Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

"""Unit tests for update_pdc.py."""

# pylint: disable=import-modules-only,import-error

import logging
from pathlib import Path
import subprocess
from unittest import mock

from pdclib import fw_ver
import pytest
from tests.common import get_test_file_path
import update_pdc


def _cp(
    stdout: str = "", rc: int = 0, stderr: str = ""
) -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(
        args=[], returncode=rc, stdout=stdout, stderr=stderr
    )


@pytest.mark.parametrize(
    ("strategy", "wp", "quirks"),
    [
        (update_pdc.STRATEGY_RW_ONLY, "1", "no_check_platform"),
        (
            update_pdc.STRATEGY_RO_RW,
            "0",
            "preserve_me=2,no_check_platform",
        ),
    ],
)
def test_build_futility_update_args(strategy, wp, quirks):
    """Verify futility update args for RW and RO+RW strategies."""
    assert update_pdc.build_futility_update_args("/tmp/ap.bin", strategy) == [
        "futility",
        "update",
        "--mode=recovery",
        f"--wp={wp}",
        "--force",
        f"--quirks={quirks}",
        "-i",
        "/tmp/ap.bin",
    ]


@pytest.mark.parametrize(
    ("argv", "expected_mode"),
    [
        (["-i", "cand.bin"], "RW"),
        (["-i", "cand.bin", "-m", "rw"], "RW"),
        (["-i", "cand.bin", "-m", "ro+rw"], "RO+RW"),
    ],
)
def test_parse_args_valid(argv, expected_mode):
    """Verify valid CLI args and case-insensitive mode parsing."""
    assert update_pdc.parse_args(argv).mode == expected_mode


@pytest.mark.parametrize(
    "bad_argv",
    [
        [],
        ["-i", "cand.bin", "-m", "RO"],
        ["-i", "cand.bin", "-m", "RO_RW"],
    ],
)
def test_parse_args_invalid(bad_argv):
    """Verify missing image and removed mode aliases are rejected."""
    with pytest.raises(SystemExit):
        update_pdc.parse_args(bad_argv)


def test_validate_candidate_image():
    """Verify candidate validation for TI, RTK, config-only, and bad CRC."""
    ti_ver = update_pdc.validate_candidate_image(
        get_test_file_path("tps6699x-GOOG0J30_00132008_TFU.bin")
    )
    assert ti_ver.vendor == fw_ver.PdcVendor.TI
    assert ti_ver.project_name == "GOOG0J30"

    rtk_ver = update_pdc.validate_candidate_image(
        get_test_file_path(
            "ocelotrvp-GOOG0H00-realtek-rts545x-firmware-0.44.3.bin"
        )
    )
    assert rtk_ver.vendor == fw_ver.PdcVendor.RTK
    assert rtk_ver.project_name == "GOOG0H00"

    with pytest.raises(ValueError, match="CRC32 invalid"):
        update_pdc.validate_candidate_image(
            get_test_file_path(
                "ocelotrvp-GOOG0H00-realtek-rts545x-"
                "firmware-0.44.3__bad_crc.bin"
            )
        )
    with pytest.raises(ValueError, match="config-only fragment"):
        update_pdc.validate_candidate_image(
            get_test_file_path("ocelotrvp-GOOG0H00-config.bin")
        )
    with pytest.raises(ValueError, match="Could not autodetect image type"):
        update_pdc.validate_candidate_image(get_test_file_path("bad_size.bin"))


def test_adb_cbfstool():
    """Verify AdbCbfsTool overrides proxy CbfsTool operations via ADB."""
    adb = mock.create_autospec(update_pdc.AdbClient, instance=True)

    with mock.patch("subprocess.check_call") as mock_check_call:
        cbfstool = update_pdc.AdbCbfsTool(adb)
    mock_check_call.assert_not_called()
    assert cbfstool.cbfstool_path == Path("cbfstool")

    adb.shell.side_effect = [
        "",
        (
            "Name\tOffset\tType\tMetadata-size\tData-size\tTotal-size\r\n"
            "rts5453_GOOG0H00.bin\t0x80000\traw\t64\t131072\t131136\r\n"
        ),
    ]
    files = cbfstool.list_contents(Path("/remote/ap.bin"), "FW_MAIN_A")
    assert adb.shell.call_args_list == [
        mock.call(["test", "-e", "/remote/ap.bin"]),
        mock.call(
            ["cbfstool", "/remote/ap.bin", "print", "-r", "FW_MAIN_A", "-k"]
        ),
    ]
    assert files == [
        {
            "name": "rts5453_GOOG0H00.bin",
            "metadata_size": 64,
            "data_size": 131072,
            "total_size": 131136,
            "offset": 0x80000,
            "type": "raw",
        }
    ]

    adb.shell.reset_mock()
    adb.shell.side_effect = None
    adb.shell.return_value = ""
    cbfstool.extract(
        Path("/remote/ap.bin"),
        "FW_MAIN_A",
        Path("rts5453_GOOG0H00.bin"),
        Path("/remote/out.bin"),
    )
    assert adb.shell.call_args_list == [
        mock.call(["test", "-e", "/remote/ap.bin"]),
        mock.call(
            [
                "cbfstool",
                "/remote/ap.bin",
                "extract",
                "-r",
                "FW_MAIN_A",
                "-n",
                "rts5453_GOOG0H00.bin",
                "-f",
                "/remote/out.bin",
            ]
        ),
    ]

    adb.shell.reset_mock()
    adb.shell.side_effect = RuntimeError("not found")
    with pytest.raises(FileNotFoundError, match="/remote/missing.bin"):
        cbfstool.list_contents(Path("/remote/missing.bin"), "FW_MAIN_A")
    assert adb.shell.call_args_list == [
        mock.call(["test", "-e", "/remote/missing.bin"])
    ]


@pytest.mark.parametrize(
    ("raw_name", "expected"),
    [
        ("rts5453_GOOG0H00", "rts5453_GOOG0H00.bin"),
        ("rts5453_GOOG0H00.bin", "rts5453_GOOG0H00.bin"),
        ("rts5453_GOOG0H00.hash", "rts5453_GOOG0H00.bin"),
    ],
)
def test_normalize_cbfs_name(raw_name, expected):
    """Verify --cbfs-name accepts bare names as well as .bin/.hash suffixes."""
    assert update_pdc.normalize_cbfs_name(raw_name) == expected


@pytest.mark.parametrize("bad_name", ["", ".bin", ".hash"])
def test_normalize_cbfs_name_invalid(bad_name):
    """Verify empty or suffix-only CBFS names are rejected."""
    with pytest.raises(ValueError, match="Invalid CBFS PDC name"):
        update_pdc.normalize_cbfs_name(bad_name)


def test_detect_cbfs_pdc_entry():
    """Verify AdbCbfsTool, ConfigName project matching, and error paths."""
    adb = mock.create_autospec(update_pdc.AdbClient, instance=True)
    multi_cbfs = (
        "Name\tOffset\tType\tMetadata-size\tData-size\tTotal-size\n"
        "rts5453_GOOG0H00.bin\t0x80000\traw\t64\t131072\t131136\n"
        "rts5453_GOOG0H00.hash\t0x9da80\traw\t64\t3\t67\n"
        "tps6699x_GOOG0Q00.bin\t0xa0000\traw\t64\t131072\t131136\n"
        "tps6699x_GOOG0Q00.hash\t0xbfa80\traw\t64\t11\t75\n"
        "tps6699x_GOOG0Q01.bin\t0xc0000\traw\t64\t131072\t131136\n"
        "tps6699x_GOOG0Q01.hash\t0xdfa80\traw\t64\t11\t75\n"
        "tps6699x_GOOG0A00.bin\t0xe0000\traw\t64\t131072\t131136\n"
        "tps6699x_GOOG0A00.hash\t0xffa80\traw\t64\t11\t75\n"
        "rts5452vb_GOOG0a00.bin\t0x100000\traw\t64\t131072\t131136\n"
        "rts5452vb_GOOG0a00.hash\t0x11fa80\traw\t64\t3\t67\n"
        "(empty)\t0x120000\tnull\t28\t65536\t65564\n"
    )
    adb.shell.side_effect = lambda cmd: (
        multi_cbfs if cmd[0] == "cbfstool" else ""
    )
    # ConfigName zeroes revision while keeping variant (GOOG0Q51 -> GOOG0Q01).
    assert (
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0Q51")
        == "tps6699x_GOOG0Q01.bin"
    )
    assert adb.shell.call_args_list[:2] == [
        mock.call(["test", "-e", "/tmp/ap.bin"]),
        mock.call(
            ["cbfstool", "/tmp/ap.bin", "print", "-r", "FW_MAIN_A", "-k"]
        ),
    ]
    assert (
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0H20")
        == "rts5453_GOOG0H00.bin"
    )
    # Base-62 config IDs are case-sensitive (GOOG0A00 vs GOOG0a00).
    assert (
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0A20")
        == "tps6699x_GOOG0A00.bin"
    )
    assert (
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0a10")
        == "rts5452vb_GOOG0a00.bin"
    )

    with pytest.raises(RuntimeError, match="has no project name"):
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", None)

    with pytest.raises(RuntimeError, match="Could not uniquely detect"):
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG9Z00")

    ambiguous_cbfs = (
        "Name\tOffset\tType\tMetadata-size\tData-size\tTotal-size\n"
        "rts5453_GOOG0H00.bin\t0x80000\traw\t64\t131072\t131136\n"
        "rts5453_GOOG0H00.hash\t0x9da80\traw\t64\t3\t67\n"
        "rts5453vb_GOOG0H00.bin\t0xa0000\traw\t64\t131072\t131136\n"
        "rts5453vb_GOOG0H00.hash\t0xbfa80\traw\t64\t3\t67\n"
    )
    adb.shell.side_effect = lambda cmd: (
        ambiguous_cbfs if cmd[0] == "cbfstool" else ""
    )
    with pytest.raises(RuntimeError, match="Could not uniquely detect"):
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0H00")

    no_pdc_cbfs = (
        "Name\tOffset\tType\tMetadata-size\tData-size\tTotal-size\n"
        "ecrw\t0x0\traw\t64\t1024\t1088\n"
    )
    adb.shell.side_effect = lambda cmd: (
        no_pdc_cbfs if cmd[0] == "cbfstool" else ""
    )
    with pytest.raises(RuntimeError, match="Could not uniquely detect"):
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/ap.bin", "GOOG0H00")

    adb.shell.side_effect = RuntimeError("missing")
    with pytest.raises(FileNotFoundError, match="/tmp/missing.bin"):
        update_pdc.detect_cbfs_pdc_entry(adb, "/tmp/missing.bin", "GOOG0H00")


def test_log_pdchipinfos():
    """Verify port discovery (peers, multi-digit) and field parsing."""
    adb = mock.create_autospec(update_pdc.AdbClient, instance=True)
    port_out = (
        "driver_name: 'ti_tps6699_pdc\x00\x00'\n"
        "fw_name_str: 'GOOG0Q51\x00  '\n"
        "fw_version_number: 0000000000132006\n"
    )
    adb.shell.side_effect = [
        "port1 port0 port0-partner port1-cable port10",
        port_out,
        port_out,
        port_out,
    ]
    info = update_pdc.log_pdchipinfos(adb, "Baseline")
    assert list(info.keys()) == [0, 1, 10]
    assert info[0] == {
        "driver_name": "ti_tps6699_pdc",
        "fw_name_str": "GOOG0Q51",
        "fw_version_number": "0000000000132006",
    }


def test_check_gbb_auxfw_sync(caplog):
    """Verify GBB auxfw sync warnings on flag presence and read error."""
    adb = mock.create_autospec(update_pdc.AdbClient, instance=True)
    adb.shell.return_value = update_pdc.GBB_FLAG_DISABLE_AUXFW_SYNC
    with caplog.at_level(logging.WARNING):
        update_pdc.check_gbb_auxfw_sync(adb)
    assert "Depthcharge will skip PDC sync" in caplog.text

    caplog.clear()
    adb.shell.side_effect = RuntimeError("gbb failed")
    with caplog.at_level(logging.WARNING):
        update_pdc.check_gbb_auxfw_sync(adb)
    assert "Could not read GBB flags" in caplog.text


def test_log_cbmem_pdc_lines(caplog):
    """Verify cbmem -1 filtering and silent handling of errors."""
    adb = mock.create_autospec(update_pdc.AdbClient, instance=True)
    adb.shell.return_value = (
        "unrelated boot line\n"
        "auxfw: updating tps6699x_GOOG0J00\n"
        "rts54xx.0: No upgrade necessary. Already at 0.68.4(GOOG0H20).\n"
        "PDC sync done\n"
    )
    with caplog.at_level(logging.INFO):
        update_pdc.log_cbmem_pdc_lines(adb, "rts5453_GOOG0H00")
    assert "auxfw: updating" in caplog.text
    assert "rts54xx.0: No upgrade necessary." in caplog.text
    assert "PDC sync done" in caplog.text
    assert "unrelated boot line" not in caplog.text

    adb.shell.side_effect = RuntimeError("cbmem unavailable")
    update_pdc.log_cbmem_pdc_lines(adb, "rts5453_GOOG0H00")


def test_adb_timeouts_and_errors():
    """Verify AdbClient timeouts and shell/push RuntimeError formatting."""
    adb = update_pdc.AdbClient(serial="ABC")
    with mock.patch("subprocess.run", return_value=_cp("ok\n")) as mock_run:
        assert adb.shell(["echo", "ok"]) == "ok"
        assert mock_run.call_args.kwargs["timeout"] == adb.DEFAULT_TIMEOUT_S
        adb.shell(
            ["futility", "read", "/tmp/ap.bin"],
            timeout=update_pdc.FLASH_TIMEOUT_S,
        )
        assert (
            mock_run.call_args.kwargs["timeout"] == update_pdc.FLASH_TIMEOUT_S
        )
        adb.wait_for_device()
        assert mock_run.call_args.kwargs["timeout"] == adb.BOOT_TIMEOUT_S

    with mock.patch(
        "subprocess.run",
        return_value=_cp(stdout="out-msg", rc=2, stderr="err-msg"),
    ):
        with pytest.raises(RuntimeError, match=r"(?s)rc=2.*out-msg.*err-msg"):
            adb.shell(["false"])
        with pytest.raises(RuntimeError, match=r"(?s)rc=2.*err-msg"):
            adb.push(Path("a.bin"), "/tmp/a.bin")

    with mock.patch(
        "subprocess.run",
        side_effect=subprocess.TimeoutExpired(
            ["adb", "wait-for-device"], adb.BOOT_TIMEOUT_S
        ),
    ):
        with pytest.raises(
            RuntimeError, match=f"timed out after {adb.BOOT_TIMEOUT_S:.1f}s"
        ):
            adb.root_and_wait()


def test_adb_root_and_wait_retry_and_failure():
    """Verify root_and_wait retries transient failures and waits for adbd."""
    adb = update_pdc.AdbClient()
    with (
        mock.patch("time.sleep") as mock_sleep,
        mock.patch(
            "subprocess.run",
            side_effect=[
                _cp(),
                _cp(rc=1, stderr="busy"),
                _cp(),
                _cp("restarting adbd as root\n"),
                _cp(),
            ],
        ),
    ):
        adb.root_and_wait(retries=2)
        assert mock_sleep.call_count == 2

    with (
        mock.patch("time.sleep"),
        mock.patch(
            "subprocess.run",
            side_effect=[_cp(), _cp(rc=1, stderr="denied")],
        ),
    ):
        with pytest.raises(RuntimeError, match="adb root failed: denied"):
            adb.root_and_wait(retries=1)


def test_reboot_and_wait():
    """Verify reboot_and_wait handles boot_id change, errors, and timeouts."""
    adb = update_pdc.AdbClient()
    with (
        mock.patch("time.sleep"),
        mock.patch(
            "subprocess.run",
            side_effect=[
                _cp("uuid-old\n"),
                _cp(),
                _cp(),
                _cp("restarting adbd as root\n"),
                _cp(),
                _cp("uuid-old\n"),
                _cp(),
                _cp(),
                _cp(),
                _cp("uuid-new\n"),
            ],
        ) as mock_run,
    ):
        assert adb.reboot_and_wait() >= 0.0
        assert mock_run.call_count == 10
        wait_timeouts = [
            call.kwargs["timeout"]
            for call in mock_run.call_args_list
            if "wait-for-device" in call.args[0]
        ]
        assert all(t > adb.DEFAULT_TIMEOUT_S for t in wait_timeouts)

    # A timeout on `adb reboot` itself should still wait for the new boot_id.
    with (
        mock.patch("time.sleep"),
        mock.patch(
            "subprocess.run",
            side_effect=[
                _cp("uuid-old\n"),
                subprocess.TimeoutExpired(["adb", "reboot"], 20.0),
                _cp(),
                _cp("adbd is already running as root\n"),
                _cp(),
                _cp("uuid-new\n"),
            ],
        ),
    ):
        assert adb.reboot_and_wait() >= 0.0

    with mock.patch(
        "subprocess.run",
        side_effect=[_cp("uuid-old\n"), _cp(rc=1, stderr="device offline")],
    ):
        with pytest.raises(RuntimeError, match="device offline"):
            adb.reboot_and_wait()


def test_parse_pdchipinfo_version():
    """Verify parsing (major, minor, patch) from ectool pdchipinfo formats."""
    assert update_pdc.parse_pdchipinfo_version(
        {"fw_version_dec": "0.0.0.0.0.19.32.8"}
    ) == (19, 32, 8)
    assert update_pdc.parse_pdchipinfo_version({"fw_version": "0x132008"}) == (
        19,
        32,
        8,
    )
    assert update_pdc.parse_pdchipinfo_version(
        {"fw_version_number": "0000000000004404"}
    ) == (0, 68, 4)
    assert (
        update_pdc.parse_pdchipinfo_version({"fw_version": "UNSUPPORTED"})
        is None
    )


def test_verify_post_update_version():
    """Verify post-reboot PDC version checks on single and multi-PDC DUTs."""
    cand_ti = fw_ver.PdcFwVer(
        19,
        32,
        8,
        "GOOG0J30",
        fw_ver.PdcVendor.TI,
        fw_ver.PdcFwSeries.TI_PRODUCTION,
    )

    # Matching port passes; NO_UPDATE port and other-project port are skipped.
    update_pdc.verify_post_update_version(
        cand_ti,
        {
            0: {
                "driver_name": "ti_tps6699_pdc",
                "fw_name_str": "GOOG0J30",
                "fw_version": "0x132008",
                "fw_update_flags": "0x0000",
            },
            1: {
                "driver_name": "ti_tps6699_pdc",
                "fw_name_str": "GOOG0J30",
                "fw_version": "0x132002",
                "fw_update_flags": "0x0001",
            },
            2: {
                "driver_name": "ti_tps6699_pdc",
                "fw_name_str": "GOOG0830",
                "fw_version": "0x160001",
                "fw_update_flags": "0x0000",
            },
        },
    )

    # Version mismatch fails.
    with pytest.raises(RuntimeError, match="Port 0: got 19.32.2"):
        update_pdc.verify_post_update_version(
            cand_ti,
            {
                0: {
                    "driver_name": "ti_tps6699_pdc",
                    "fw_name_str": "GOOG0J30",
                    "fw_version": "0x132002",
                    "fw_update_flags": "0x0000",
                }
            },
        )

    # Config revision mismatch fails even with matching numeric version.
    with pytest.raises(RuntimeError, match="GOOG0J20"):
        update_pdc.verify_post_update_version(
            cand_ti,
            {
                0: {
                    "driver_name": "ti_tps6699_pdc",
                    "fw_name_str": "GOOG0J20",
                    "fw_version": "0x132008",
                    "fw_update_flags": "0x0000",
                }
            },
        )

    # No matching updatable port fails.
    with pytest.raises(RuntimeError, match="no updatable port matched"):
        update_pdc.verify_post_update_version(
            cand_ti,
            {
                0: {
                    "driver_name": "realtek_rts54_pdc",
                    "fw_name_str": "GOOG0H00",
                    "fw_version": "0x4404",
                    "fw_update_flags": "0x0000",
                }
            },
        )

    # Candidate without project_name filters by vendor driver name.
    cand_no_proj = fw_ver.PdcFwVer(
        19,
        32,
        8,
        None,
        fw_ver.PdcVendor.TI,
        fw_ver.PdcFwSeries.TI_PRODUCTION,
    )
    update_pdc.verify_post_update_version(
        cand_no_proj,
        {
            0: {
                "driver_name": "realtek_rts54_pdc",
                "fw_name_str": "GOOG0H00",
                "fw_version": "0x4404",
            },
            1: {
                "driver_name": "ti_tps6699_pdc",
                "fw_version_dec": "0.0.0.0.0.19.32.8",
            },
        },
    )


def test_update_workflow_and_cleanup():
    """Verify update workflow, pre-flight rejection, and cleanup flags."""
    cand = get_test_file_path("tps6699x-GOOG0J30_00132008_TFU.bin")

    # Invalid candidate fails before touching ADB.
    with mock.patch.object(update_pdc, "AdbClient") as mock_adb_cls:
        assert (
            update_pdc.main(["-i", str(get_test_file_path("bad_size.bin"))])
            == 1
        )
        mock_adb_cls.assert_not_called()

    def make_adb(post_fw_ver: str = "0x132008"):
        adb = mock.create_autospec(update_pdc.AdbClient, instance=True)
        adb.reboot_and_wait.return_value = 42.0
        cbfs_out = (
            "Name\tOffset\tType\tMetadata-size\tData-size\tTotal-size\n"
            "tps6699x_GOOG0J00.bin\t0xa0000\traw\t64\t131072\t131136\n"
            "tps6699x_GOOG0J00.hash\t0xbfa80\traw\t64\t11\t75\n"
        )
        ectool_calls = 0
        shell_outputs = {
            "futility gbb": "0x0",
            "ls": "port0",
            "cbfstool": cbfs_out,
            "sha256sum": "deadbeef  /data/local/tmp/file\n",
            "cbmem": "PDC sync ok\n",
        }

        def fake_shell(
            args, *, check=True, timeout=None
        ):  # pylint: disable=unused-argument
            nonlocal ectool_calls
            cmd = " ".join(args)
            if cmd.startswith("ectool"):
                ectool_calls += 1
                ver = "0x132002" if ectool_calls == 1 else post_fw_ver
                return (
                    "driver_name: 'ti_tps6699_pdc'\n"
                    "fw_name_str: 'GOOG0J30'\n"
                    f"fw_version: {ver}\n"
                    "fw_update_flags: 0x0000\n"
                )
            for key, val in shell_outputs.items():
                if cmd.startswith(key):
                    return val
            return ""

        adb.shell.side_effect = fake_shell
        return adb

    adb = make_adb()
    with mock.patch.object(update_pdc, "AdbClient", return_value=adb):
        assert update_pdc.main(["-i", str(cand)]) == 0
    adb.push.assert_called_once_with(cand, update_pdc.REMOTE_CANDIDATE_BLOB)
    adb.reboot_and_wait.assert_called_once()
    assert any(c.args[0][0] == "rm" for c in adb.shell.call_args_list)

    # Post-reboot version mismatch fails and still cleans up temp files.
    adb_mismatch = make_adb(post_fw_ver="0x132002")
    with mock.patch.object(update_pdc, "AdbClient", return_value=adb_mismatch):
        assert update_pdc.main(["-i", str(cand)]) == 1
    assert any(c.args[0][0] == "rm" for c in adb_mismatch.shell.call_args_list)

    adb_no_reboot = make_adb()
    with mock.patch.object(update_pdc, "AdbClient", return_value=adb_no_reboot):
        assert (
            update_pdc.main(
                [
                    "-i",
                    str(cand),
                    "--cbfs-name",
                    "tps6699x_GOOG0J00",
                    "--no-reboot",
                ]
            )
            == 0
        )
    adb_no_reboot.reboot_and_wait.assert_not_called()
    assert any(
        f"tps6699x_GOOG0J00.bin:{update_pdc.REMOTE_CANDIDATE_BLOB}" in c.args[0]
        for c in adb_no_reboot.shell.call_args_list
    )
    assert any(c.args[0][0] == "rm" for c in adb_no_reboot.shell.call_args_list)

    adb_keep = make_adb()
    with mock.patch.object(update_pdc, "AdbClient", return_value=adb_keep):
        assert (
            update_pdc.main(["-i", str(cand), "--no-reboot", "--keep-files"])
            == 0
        )
    assert not any(c.args[0][0] == "rm" for c in adb_keep.shell.call_args_list)
