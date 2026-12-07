# Copyright 2026 The ChromiumOS Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

"""Autodetect and parse standalone TI and Realtek PDC FW binaries."""

from pathlib import Path

from pdclib import fw_ver
from pdclib import rtk_utils
from pdclib import ti_constants
from pdclib import ti_utils


TI_HEADERS = (
    ti_constants.TiHeader.TFU_BUNDLE_TYPE_A,
    ti_constants.TiHeader.TFU_BUNDLE_TYPE_B,
    ti_constants.TiHeader.APPCONFIG_SECTION,
)


class UnknownImageTypeError(ValueError):
    """Raised when a standalone PDC binary format cannot be autodetected."""


def parse_pdc_fw_image(path: Path) -> fw_ver.PdcFwVer:
    """Autodetects and parses a standalone TI or Realtek PDC binary.

    Verifies Realtek CRC32 checksums on full FW images.

    Raises:
        FileNotFoundError: If path does not exist or is not a regular file.
        UnknownImageTypeError: If the image format cannot be autodetected.
        ValueError: If a Realtek full FW image fails CRC32 verification.
    """
    if not path.is_file():
        raise FileNotFoundError(str(path))

    with open(path, "rb") as f:
        header = f.read(4)

    if header in TI_HEADERS:
        return ti_utils.read_base_fw_ver_and_proj_name(path)

    size = path.stat().st_size
    if size == rtk_utils.RtkFwOffset.TOTAL_SIZE:
        fw = rtk_utils.RtkFwBinary(path)
        if not fw.verify_crc32():
            raise ValueError(
                f"CRC32 invalid. Expected 0x{fw.get_file_crc32():08x}, "
                f"but calculated 0x{fw.calc_crc32():08x}"
            )
        return fw.get_version()

    if size == rtk_utils.RtkFwOffset.CONFIG_RANGE_LENGTH:
        return rtk_utils.RtkConfigFragment(path).get_version()

    raise UnknownImageTypeError(f"Could not autodetect image type for {path}")
