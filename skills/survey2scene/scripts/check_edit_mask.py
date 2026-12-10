"""Compare an edited image with a fixed black/white mask without writing images."""

import argparse
from pathlib import Path

from PIL import Image, ImageChops


def read_image(path, *, is_mask=False):
    with Image.open(path) as image:
        if getattr(image, "n_frames", 1) != 1 or image.getexif().get(274, 1) != 1:
            raise ValueError(f"{path}: use a single frame in its displayed orientation")
        if is_mask:
            if image.mode not in ("1", "L") or "transparency" in image.info:
                raise ValueError(f"{path}: supply an opaque black/white grayscale mask")
            return image.convert("L")
        if image.mode not in ("L", "LA", "RGB", "RGBA"):
            raise ValueError(f"{path}: supply an 8-bit grayscale or RGB image")
        if image.format == "PNG":
            with path.open("rb") as stream:
                if stream.read(25)[24] > 8:
                    raise ValueError(f"{path}: use an 8-bit PNG")
        return image.convert("RGBA"), image.info.get("icc_profile")


def check_edit(original_path, edited_path, mask_path):
    original, original_profile = read_image(original_path)
    edited, edited_profile = read_image(edited_path)
    mask = read_image(mask_path, is_mask=True)
    if original.size != edited.size or original.size != mask.size:
        raise ValueError("Original, edited image and mask must have identical dimensions")
    if original_profile != edited_profile:
        raise ValueError("Original and edited image have different ICC profiles")
    histogram = mask.histogram()
    if not histogram[0] or not histogram[255] or any(histogram[1:255]):
        raise ValueError("Mask must contain protected (0) and editable (255) pixels only")

    # Include RGB-only changes even when the alpha channel is identical.
    red, green, blue, alpha = ImageChops.difference(original, edited).split()
    changes = ImageChops.lighter(
        ImageChops.lighter(red, green), ImageChops.lighter(blue, alpha)
    )
    outside = ImageChops.multiply(changes, ImageChops.invert(mask))
    total_pixels = original.width * original.height
    total_changed = total_pixels - changes.histogram()[0]
    protected_changed = total_pixels - outside.histogram()[0]
    return total_changed - protected_changed, protected_changed, outside.getbbox()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("edited", type=Path)
    parser.add_argument("mask", type=Path, help="Black protects pixels, white allows edits")
    args = parser.parse_args()
    try:
        inside, outside, bounds = check_edit(args.original, args.edited, args.mask)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.error(str(error))
    print(f"Changed pixels inside={inside}, outside={outside}")
    if bounds:
        print(f"Protected changes (left, top, right exclusive, bottom exclusive)={bounds}")
    if inside == 0:
        print("No change detected in the selected region")
    return 0 if inside and not outside else 1


if __name__ == "__main__":
    raise SystemExit(main())
