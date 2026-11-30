# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "pillow",
# ]
# ///

import argparse
from pathlib import Path
from typing import Final

from PIL import Image

ICON_SIZES: Final = [
    (16, 16),
    (32, 32),
    (48, 48),
    (64, 64),
    (128, 128),
    (256, 256),
]

SUPPORTED_FORMATS: Final = ("ico", "icns", "png")


def convert_icon(
    image_path: Path,
    output_directory: Path,
    formats: list[str],
) -> list[Path]:
    """Convert an image into application icon formats."""
    output_directory.mkdir(parents=True, exist_ok=True)

    exported_icons: list[Path] = []

    with Image.open(image_path) as source:
        image = source.convert("RGBA")

        for icon_format in formats:
            output_path = (
                output_directory / f"{image_path.stem}.{icon_format}"
            )

            if icon_format == "ico":
                image.save(output_path, sizes=ICON_SIZES)
            else:
                image.save(output_path)

            exported_icons.append(output_path)

    return exported_icons


def main() -> None:
    """Run the icon converter."""
    parser = argparse.ArgumentParser(
        description="Convert images into application icons."
    )

    parser.add_argument(
        "image_path",
        type=Path,
        help="Path to the source image.",
    )

    parser.add_argument(
        "-f",
        "--formats",
        nargs="+",
        choices=SUPPORTED_FORMATS,
        default=["ico", "icns"],
        help="Icon formats to generate.",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output directory.",
    )

    args = parser.parse_args()

    image_path = args.image_path.expanduser()
    output_directory = args.output or image_path.parent / "icons"

    try:
        icons = convert_icon(
            image_path,
            output_directory.expanduser(),
            args.formats,
        )

        for icon in icons:
            print(f"Created: {icon}")

    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
