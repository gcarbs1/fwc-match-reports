#!/usr/bin/env python3
"""Export *_viz.html pages to high-quality A4 PDFs using a local Chrome/Chromium install.

Usage:
    python3 save_pdf.py                    # export every *_viz.html in this folder
    python3 save_pdf.py 2_viz.html         # export just this one -> 2_viz.pdf
    python3 save_pdf.py input.html out.pdf # explicit input/output
"""
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
CHROME_NAMES = ["google-chrome", "chromium-browser", "chromium", "chrome", "brave-browser"]


def find_browser() -> str:
    for path in CHROME_CANDIDATES:
        if Path(path).exists():
            return path
    for name in CHROME_NAMES:
        found = shutil.which(name)
        if found:
            return found
    sys.exit(
        "Could not find Chrome/Chromium/Brave/Edge installed. "
        "Install one of them or edit CHROME_CANDIDATES in save_pdf.py."
    )


def export(input_html: Path, output_pdf: Path) -> None:
    if not input_html.exists():
        sys.exit(f"Input file not found: {input_html}")

    browser = find_browser()
    file_url = input_html.resolve().as_uri()

    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        "--window-size=1240,1754",  # stay well above any mobile CSS breakpoint
        "--virtual-time-budget=8000",  # let web fonts + flag images finish loading
        f"--print-to-pdf={output_pdf}",
        file_url,
    ]
    if platform.system() == "Linux":
        cmd.insert(1, "--no-sandbox")

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 or not output_pdf.exists():
        sys.exit(f"PDF export failed.\n{result.stdout}\n{result.stderr}")

    size_kb = output_pdf.stat().st_size / 1024
    print(f"Saved {output_pdf.name} ({size_kb:.0f} KB) -> {output_pdf}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        in_path = Path(sys.argv[1])
        out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else in_path.with_suffix(".pdf")
        export(in_path, out_path)
    else:
        pages = sorted(ROOT.glob("*_viz.html"))
        if not pages:
            sys.exit("No *_viz.html files found in this folder.")
        for html_path in pages:
            export(html_path, html_path.with_suffix(".pdf"))
