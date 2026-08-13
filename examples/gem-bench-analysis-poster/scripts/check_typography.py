import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILES = sorted((ROOT / "src").glob("*.tex")) + sorted(
    (ROOT / "src").glob("*.sty")
)

ALLOWED_FONT_SIZES = {"26", "42", "64"}
REQUIRED_TYPE_TOKENS = {
    "GemBodyType": "26",
    "GemHeadingType": "42",
    "GemDisplayType": "64",
}
FORBIDDEN_SIZE_COMMANDS = (
    "tiny",
    "scriptsize",
    "footnotesize",
    "small",
    "normalsize",
    "large",
    "Large",
    "LARGE",
    "huge",
    "Huge",
    "textsuperscript",
)


def fail(message: str) -> None:
    raise SystemExit(f"typography check failed: {message}")


def main() -> None:
    sources = {path: path.read_text(encoding="utf-8") for path in SOURCE_FILES}
    combined = "\n".join(sources.values())

    declared_sizes = set(re.findall(r"\\fontsize\s*\{\s*([^}]+?)\s*\}", combined))
    unexpected_sizes = declared_sizes - ALLOWED_FONT_SIZES
    if unexpected_sizes:
        fail(f"unexpected font sizes: {sorted(unexpected_sizes)}")
    if declared_sizes != ALLOWED_FONT_SIZES:
        fail(
            f"expected exactly {sorted(ALLOWED_FONT_SIZES)}, found {sorted(declared_sizes)}"
        )

    for token, size in REQUIRED_TYPE_TOKENS.items():
        declaration = re.compile(
            rf"\\newcommand\{{\\{token}\}}"
            rf"\{{\\fontsize\{{{size}\}}\{{[^}}]+\}}\\selectfont\}}"
        )
        if not declaration.search(combined):
            fail(f"missing canonical {token}={size}pt declaration")

    for path, source in sources.items():
        for command in FORBIDDEN_SIZE_COMMANDS:
            if re.search(rf"\\{command}(?![A-Za-z])", source):
                fail(f"forbidden size-changing command \\{command} in {path.name}")

    print("typography check passed: exactly 26pt, 42pt, and 64pt")


if __name__ == "__main__":
    main()
