#!/usr/bin/env vpython3
# Copyright 2026 The ChromiumOS Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

"""Tool to report PDC firmware version and project name."""

import argparse
from pathlib import Path
import sys

from pdclib import pdc_image


def main(argv: list[str] | None = None) -> int:
    """Parse CLI args and print PDC firmware version info."""
    parser = argparse.ArgumentParser(
        description="Report PDC FW version and project name"
    )
    parser.add_argument("image", type=Path, help="Path to PDC FW image")
    args = parser.parse_args(argv)

    try:
        ver = pdc_image.parse_pdc_fw_image(args.image)
    except FileNotFoundError:
        print(f"Error: File {args.image} does not exist", file=sys.stderr)
        return 1
    except pdc_image.UnknownImageTypeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:  # pylint: disable=broad-except
        raise RuntimeError(f"Error parsing image {args.image}") from e

    print(ver)
    return 0


if __name__ == "__main__":
    sys.exit(main())
