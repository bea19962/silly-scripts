from pathlib import Path

from PIL import Image

ASSETS = Path("assets")

with Image.open(ASSETS / "icon.png") as source:
    image = source.convert("RGBA")

    image.save(
        ASSETS / "icon.ico",
        sizes=[
            (16, 16),
            (32, 32),
            (48, 48),
            (64, 64),
            (128, 128),
            (256, 256),
        ],
    )

    image.save(ASSETS / "icon.icns")
