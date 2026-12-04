#!/usr/bin/env python3
"""Build the shared README covers as self-contained, editable SVG assets."""
import argparse
from pathlib import Path

MARK = "M50 40C40 31 33 25 25 25C16 25 11.5 31 11.5 38.5C11.5 46 17.5 52.5 25 52.5C34 52.5 41.5 46 50 40C58.5 33.5 66 25 75 25C84 25 88.5 31 88.5 38.5C88.5 46 82.5 52.5 75 52.5C66 52.5 58.5 46 50 40M50 40V79"


def cover(project, dark):
    portal = project == "portal"
    bg = "#202621" if dark else "#f5f7f3"
    ink = "#f0f2e9" if dark else "#20271f"
    muted = "#b4bfaa" if dark else "#63715b"
    accent = "#bdcf94" if portal else ("#8ac49d" if dark else "#188451")
    line = "#3b4739" if dark else "#dce3d5"
    title = "All in WAN" if portal else "ExcelBomb"
    subtitle = "日常所需，都在这里。" if portal else "让表格工作，更顺手。"
    context = "表格 · 文档 · 提醒 · 归档 · 音视频" if portal else "拆表 · 合表 · Lookup"
    identity = "LOCAL TOOLS, ONE PLACE." if portal else "YOUR SPREADSHEETS, SIMPLIFIED."
    if portal:
        art = f'''<g transform="translate(844 49)">
          <path d="{MARK}" transform="translate(-68 -21) scale(3.1)" fill="none" stroke="{accent}" stroke-width="1" opacity=".14"/>
          <rect width="242" height="242" rx="67" fill="#20221f"/>
          <path d="{MARK}" transform="scale(2.42)" fill="none" stroke="#f2f0e7" stroke-width="4.3" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="174.24" cy="93.17" r="8.2" fill="#b9cd91"/>
        </g>'''
    else:
        cells = []
        for row in range(3):
            for col in range(4):
                fill = "#d4e8d8" if col == 1 else "#eef7ef"
                cells.append(f'<rect x="{22+col*51}" y="{91+row*35}" width="44" height="25" rx="4" fill="{fill}"/>')
        art = f'''<g transform="translate(826 67) rotate(-6 130 110)">
          <rect x="9" y="10" width="253" height="211" rx="23" fill="{line}"/>
          <rect width="253" height="211" rx="23" fill="#188451"/>
          <text x="22" y="45" fill="#f3f8f0" font-size="24" font-weight="600">ExcelBomb</text>
          <path d="M22 67H231" stroke="#91c7a4"/>
          {''.join(cells)}
        </g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-labelledby="title desc">
      <title id="title">{title}</title><desc id="desc">{subtitle} {context}</desc>
      <rect width="1200" height="340" rx="28" fill="{bg}"/>
      <g font-family="Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif">
        <g transform="translate(54 25) scale(.42)" color="{muted}"><path d="{MARK}" fill="none" stroke="currentColor" stroke-width="4.3" stroke-linecap="round"/><circle cx="72" cy="38.5" r="3.4" fill="{accent}"/></g>
        <text x="106" y="53" font-size="16" letter-spacing="2.2" fill="{muted}">TOOLS BY WAN YE</text>
        <text x="60" y="158" font-size="79" font-weight="600" letter-spacing="-3" fill="{ink}">{title}</text>
        <text x="63" y="212" font-size="28" fill="{ink}">{subtitle}</text>
        <text x="63" y="255" font-size="19" fill="{muted}">{context}</text>
        <path d="M63 289H119" stroke="{accent}" stroke-width="3"/>
        <text x="135" y="295" font-size="14" letter-spacing="1.7" fill="{muted}">{identity}</text>
        {art}
      </g>
    </svg>\n'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", choices=["portal", "excelbomb"])
    parser.add_argument("--output", type=Path, default=Path("docs/assets"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        (args.output / f"cover-{theme}.svg").write_text(cover(args.project, theme == "dark"), encoding="utf-8")


if __name__ == "__main__":
    main()
