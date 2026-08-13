from pathlib import Path
from PIL import Image, ImageStat


ROOT = Path(__file__).resolve().parents[1]
RENDERED = ROOT / "build" / "rendered" / "main.png"

PAPER_SIZE_MM = (841, 1189)
RENDER_DPI = 96
EXPECTED_SIZE = tuple(round(mm / 25.4 * RENDER_DPI) for mm in PAPER_SIZE_MM)
MAX_LIGHTNESS_MEAN = 252.0
MIN_LIGHTNESS_STDDEV = 8.0


def main() -> None:
    rendered = Image.open(RENDERED).convert("RGB")

    if rendered.size != EXPECTED_SIZE:
        raise SystemExit(f"rendered size mismatch: {rendered.size} != {EXPECTED_SIZE}")

    lightness = rendered.convert("L")
    stat = ImageStat.Stat(lightness)
    mean = stat.mean[0]
    stddev = stat.stddev[0]
    if mean > MAX_LIGHTNESS_MEAN or stddev < MIN_LIGHTNESS_STDDEV:
        raise SystemExit(
            "render appears blank or under-populated: "
            f"mean={mean:.4f}, stddev={stddev:.4f}"
        )

    print(
        "render check passed: "
        f"size={rendered.size}, lightness_mean={mean:.4f}, lightness_stddev={stddev:.4f}"
    )


if __name__ == "__main__":
    main()
