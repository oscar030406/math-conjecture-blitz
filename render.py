"""Rebuild the PDFs of the papers written in Markdown, in both languages, with Pandoc and XeLaTeX.

Usage: python render.py [FOLDER ...] [--font "Microsoft YaHei"]
"""
import argparse
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
# Paper and Markdown variant. The last two papers start ordinary paragraphs with "(a)" or "(b)",
# which Pandoc would turn into lists.
PAPERS = {
    "zhan-bie-conjecture-1": ("proof", "markdown"),
    "zhan-bie-conjecture-2": ("proof", "markdown"),
    "fuglede-f2-9": ("proof", "markdown"),
    "direct-sum-dimensions": ("paper", "markdown-fancy_lists"),
    "largest-sum-dominant-subset": ("paper", "markdown-fancy_lists"),
}


def render(docs, name, source, font=None):
    # The English text needs no CJK font, which would also widen its apostrophes. For the
    # Chinese copy, smart quotes are off so that an apostrophe stays a Latin character.
    if font:
        source += "-smart"
    cjk = ["-V", "CJKmainfont=" + font] if font else []
    subprocess.run(
        ["pandoc", name + ".md", "--from=" + source, "--pdf-engine=xelatex",
         "-V", "papersize=a4", "-V", "geometry:margin=25mm", "-V", "fontsize=11pt",
         "-V", "colorlinks=true", *cjk, "-o", name + ".pdf"],
        cwd=docs, check=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="*", metavar="FOLDER", help="default: all five folders")
    parser.add_argument("--font", default="Microsoft YaHei", help="installed CJK font for the Chinese copies")
    args = parser.parse_args()
    for folder in args.folders or PAPERS:
        name, source = PAPERS[folder]
        render(ROOT / folder / "docs", name, source)
        render(ROOT / folder / "docs", name + ".zh-CN", source, args.font)
