"""Render the English paper and its Chinese copy with Pandoc and XeLaTeX."""
import argparse
from pathlib import Path
import subprocess

DOCS = Path(__file__).resolve().parent


def render(name, font=None):
    # The English text needs no CJK font, which would also widen its apostrophes. For the
    # Chinese copy, smart quotes are off so that an apostrophe stays a Latin character.
    # Lettered lists are off, so that a paragraph starting with "(b)" stays an ordinary paragraph.
    cjk = ["-V", "CJKmainfont=" + font] if font else []
    source = "markdown-fancy_lists" + ("-smart" if font else "")
    subprocess.run(
        ["pandoc", name + ".md", "--from=" + source, "--pdf-engine=xelatex",
         "-V", "papersize=a4", "-V", "geometry:margin=25mm", "-V", "fontsize=11pt",
         "-V", "colorlinks=true", *cjk, "-o", name + ".pdf"],
        cwd=DOCS, check=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", default="Microsoft YaHei", help="installed CJK font family")
    args = parser.parse_args()
    render("paper")
    render("paper.zh-CN", args.font)
