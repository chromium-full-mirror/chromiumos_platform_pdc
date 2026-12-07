# Copyright 2026 The ChromiumOS Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

"""Test pdclib/pdc_image.py."""

# pylint: disable=import-modules-only,import-error

from pdclib import fw_ver
from pdclib import pdc_image
import pytest
from tests.common import get_test_file_path


def test_parse_non_existent_file():
    """Verify missing files raise FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        pdc_image.parse_pdc_fw_image(get_test_file_path("non_existent.bin"))


def test_parse_unknown_image():
    """Verify unrecognized files raise UnknownImageTypeError."""
    with pytest.raises(
        pdc_image.UnknownImageTypeError,
        match="Could not autodetect image type",
    ):
        pdc_image.parse_pdc_fw_image(get_test_file_path("bad_size.bin"))


def test_parse_ti_image_a():
    """Verify parsing a TI type A TFU image."""
    ver = pdc_image.parse_pdc_fw_image(
        get_test_file_path("tps6699x-GOOG0J30_00132002_TFU.bin")
    )
    assert ver == fw_ver.PdcFwVer(
        19,
        32,
        2,
        "GOOG0J30",
        fw_ver.PdcVendor.TI,
        fw_ver.PdcFwSeries.TI_PRODUCTION,
    )


def test_parse_ti_image_b():
    """Verify parsing a TI type B TFU image."""
    ver = pdc_image.parse_pdc_fw_image(
        get_test_file_path("tps6699xb-GOOG0b00_00160001_TFU.bin")
    )
    assert ver == fw_ver.PdcFwVer(
        22,
        0,
        1,
        "GOOG0b00",
        fw_ver.PdcVendor.TI,
        fw_ver.PdcFwSeries.TI_PRODUCTION,
    )


def test_parse_rtk_fw_image():
    """Verify parsing a full Realtek FW image."""
    ver = pdc_image.parse_pdc_fw_image(
        get_test_file_path(
            "ocelotrvp-GOOG0H00-realtek-rts545x-firmware-0.44.3.bin"
        )
    )
    assert ver == fw_ver.PdcFwVer(
        0,
        44,
        3,
        "GOOG0H00",
        fw_ver.PdcVendor.RTK,
        fw_ver.PdcFwSeries.RTK_BRINGUP,
    )


def test_parse_rtk_fw_image_bad_crc32():
    """Verify a Realtek FW image with bad CRC32 raises ValueError."""
    with pytest.raises(ValueError, match="CRC32 invalid"):
        pdc_image.parse_pdc_fw_image(
            get_test_file_path(
                "ocelotrvp-GOOG0H00-realtek-rts545x-"
                "firmware-0.44.3__bad_crc.bin"
            )
        )


def test_parse_rtk_cfg_image():
    """Verify parsing a standalone Realtek config fragment."""
    ver = pdc_image.parse_pdc_fw_image(
        get_test_file_path("ocelotrvp-GOOG0H00-config.bin")
    )
    assert ver == fw_ver.PdcFwVer(
        None,
        None,
        3,
        "GOOG0H00",
        fw_ver.PdcVendor.RTK,
        fw_ver.PdcFwSeries.CONFIG_ONLY,
    )
