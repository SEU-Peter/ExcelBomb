#!/usr/bin/env python3
"""Build the shared README covers as self-contained, editable SVG assets."""
import argparse
from pathlib import Path

MARK = "M50 40C40 31 33 25 25 25C16 25 11.5 31 11.5 38.5C11.5 46 17.5 52.5 25 52.5C34 52.5 41.5 46 50 40C58.5 33.5 66 25 75 25C84 25 88.5 31 88.5 38.5C88.5 46 82.5 52.5 75 52.5C66 52.5 58.5 46 50 40M50 40V79"


def wordmark(x, y, size, color):
    """Shape the website's actual Pacifico font and export portable outlines."""
    try:
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
        from fontTools.ttLib import TTFont
        import uharfbuzz as hb
    except ImportError as error:
        raise SystemExit("Install scripts/requirements-doc-assets.txt to rebuild ExcelBomb covers.") from error
    source = Path(__file__).resolve().parents[1] / "site/dist/vendor/pacifico.ttf"
    font = TTFont(source)
    glyphs = font.getGlyphSet()
    order = font.getGlyphOrder()
    units = font["head"].unitsPerEm
    face = hb.Face(source.read_bytes())
    shaping_font = hb.Font(face)
    shaping_font.scale = (units, units)
    hb.ot_font_set_funcs(shaping_font)
    buffer = hb.Buffer()
    buffer.add_str("ExcelBomb")
    buffer.guess_segment_properties()
    hb.shape(shaping_font, buffer, {"kern": True, "liga": True, "calt": True})
    pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.2f}".rstrip("0").rstrip("."))
    advance = 0
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        offset = (1, 0, 0, 1, advance + position.x_offset, position.y_offset)
        glyphs[order[info.codepoint]].draw(TransformPen(pen, offset))
        advance += position.x_advance
    font.close()
    scale = size / units
    return f'<path data-font-family="Pacifico" transform="translate({x} {y}) scale({scale:.6f} {-scale:.6f})" d="{pen.getCommands()}" fill="{color}"/>'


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
                cells.append(f'<rect x="{22+col*51}" y="{78+row*32}" width="44" height="23" rx="3" fill="{fill}" stroke="#d0e6d5" stroke-width=".7"/>')
        art = f'''<g stroke-linecap="round" stroke-linejoin="round">
          <path d="M793 123C801 80 841 62 895 67M1092 240c28-12 39-32 34-60" fill="none" stroke="{accent}" stroke-width="1.2" stroke-dasharray="3 7" opacity=".45"/>
          <g transform="translate(869 62) rotate(8 105 95)">
            <path d="M15 0H190l24 26v147q0 17-17 17H15Q0 190 0 175V15Q0 0 15 0Z" fill="{line}" stroke="{muted}" stroke-width="1.3"/>
            <path d="M190 0v26h24" fill="none" stroke="{muted}" stroke-width="1.3"/>
          </g>
          <g transform="translate(809 87) rotate(-8 126 100)">
          <rect x="7" y="8" width="253" height="194" rx="17" fill="#163b2e" opacity=".16"/>
          <path d="M18 0H234Q253 0 253 18V177Q253 194 235 194H18Q0 194 0 176V18Q0 0 18 0Z" fill="#188451" stroke="#24553b" stroke-width="1.8"/>
          <circle cx="22" cy="36" r="3" fill="none" stroke="#d9ead5" stroke-width="1.4"/>
          {wordmark(36, 47, 26, '#f3f8f0')}
          <path d="M22 62H231" fill="none" stroke="#91c7a4" stroke-width="1.1"/>
          {''.join(cells)}
          <path d="M23 180h70m7 0h17" fill="none" stroke="#b6d8bf" stroke-width="1.5"/>
          </g>
          <g transform="translate(784 231) rotate(-10 38 38)">
            <rect x="4" y="5" width="75" height="66" rx="8" fill="#163b2e" opacity=".12"/>
            <rect width="75" height="66" rx="8" fill="#f6f5e9" stroke="#6b8e6e" stroke-width="1.6"/>
            <path d="M13 16h48M13 28h48M13 40h48M29 16v35m16-35v35" fill="none" stroke="#9db59a" stroke-width="1.1"/>
            <path d="m14 52 6 5 12-12" fill="none" stroke="#278354" stroke-width="2"/>
          </g>
          <g transform="translate(1094 215) rotate(12)">
            <path d="m16 19 23 24" fill="none" stroke="#234832" stroke-width="13"/>
            <path d="m16 19 23 24" fill="none" stroke="#83ab7d" stroke-width="8"/>
            <circle r="29" fill="#dcebdc" stroke="#3f7050" stroke-width="2.3"/>
            <path d="M-19-7H17M-19 4H17M-8-19v37M5-19v37" fill="none" stroke="#9ebba0" stroke-width="1.5"/>
            <path d="M-18-12q4-7 11-7" fill="none" stroke="#f7fbf1" stroke-width="3"/>
          </g>
          <path d="m1128 92 4 9 10 1-8 6 2 10-8-6-9 5 3-10-7-7 10 1Z" fill="#d8dfad" stroke="#8da16b" stroke-width="1"/>
        </g>'''
    heading = f'<text x="60" y="158" font-size="79" font-weight="600" letter-spacing="-3" fill="{ink}">{title}</text>' if portal else wordmark(61, 159, 89, accent)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-labelledby="title desc">
      <title id="title">{title}</title><desc id="desc">{subtitle} {context}</desc>
      <rect width="1200" height="340" rx="28" fill="{bg}"/>
      <g font-family="Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif">
        <g transform="translate(54 25) scale(.42)" color="{muted}"><path d="{MARK}" fill="none" stroke="currentColor" stroke-width="4.3" stroke-linecap="round"/><circle cx="72" cy="38.5" r="3.4" fill="{accent}"/></g>
        <text x="106" y="53" font-size="16" letter-spacing="2.2" fill="{muted}">TOOLS BY WAN YE</text>
        {heading}
        <text x="63" y="212" font-size="28" fill="{ink}">{subtitle}</text>
        <text x="63" y="255" font-size="19" fill="{muted}">{context}</text>
        <path d="M63 289H119" stroke="{accent}" stroke-width="3"/>
        <text x="135" y="295" font-size="14" letter-spacing="1.7" fill="{muted}">{identity}</text>
        {art}
      </g>
    </svg>\n'''


def icons(output):
    paths = {
        "open": 'M14 4h6v6M20 4 11 13M10 4H5a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-5',
        "file": 'M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9ZM14 3v6h6M9 14h6M9 17h6',
        "download": 'M12 3v12m-4-4 4 4 4-4M4 16v5h16v-5',
        "book": 'M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1Zm0 0v14',
        "history": 'M4 10a8 8 0 1 1 1 7M4 4v6h6M12 7v5l3 2',
        "play": 'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM10 8l6 4-6 4Z',
        "layers": 'm12 3 10 5-10 5L2 8Zm-9 10 9 5 9-5M3 18l9 5 9-5',
        "shield": 'm12 3-8 3v6c0 5 8 9 8 9s8-4 8-9V6Zm-4 9 3 3 5-6',
        "pen": 'm15 5 4 4M4 20l4-1L20 7a2.8 2.8 0 0 0-4-4L4 15ZM4 20h6',
        "split": 'M4 4h16v5H4ZM8 9v5H4v6h6v-6H8M16 9v5h-2v6h6v-6h-4',
        "merge": 'M4 4h6v6H4ZM14 4h6v6h-6ZM7 10v4h10v-4M12 14v6M7 20h10',
        "search": 'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6M7 8h6M7 11h4',
    }
    folder = output / "icons"
    folder.mkdir(exist_ok=True)
    for name, data in paths.items():
        (folder / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><path d="{data}" fill="none" stroke="#78916e" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>\n', encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", choices=["portal", "excelbomb"])
    parser.add_argument("--output", type=Path, default=Path("docs/assets"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        (args.output / f"cover-{theme}.svg").write_text(cover(args.project, theme == "dark"), encoding="utf-8")
    if args.project == "excelbomb":
        icons(args.output)


if __name__ == "__main__":
    main()
