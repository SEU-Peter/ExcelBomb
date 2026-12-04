"""Build a concise feature guide and themed icons from pinned Lucide SVGs."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/assets/icons/source"
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


def icon_content(name):
    manifest = json.loads((SOURCE / "manifest.json").read_text())
    source = SOURCE / (manifest["icons"][name] + ".svg")
    root = ET.parse(source).getroot()
    return "".join(ET.tostring(child, encoding="unicode") for child in root)


def icon(name, x, y, size, color):
    return f'<g transform="translate({x} {y}) scale({size / 24})" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon_content(name)}</g>'


def write_icons(output):
    manifest = json.loads((SOURCE / "manifest.json").read_text())
    folder = output / "icons"
    folder.mkdir(exist_ok=True)
    for name, upstream in manifest["icons"].items():
        root = ET.parse(SOURCE / (upstream + ".svg")).getroot()
        root.attrib.pop("class", None)
        root.set("color", "#6c8565")
        root.set("width", "24")
        root.set("height", "24")
        metadata = ET.Element(f"{{{SVG}}}metadata")
        metadata.text = f'Lucide icon: {upstream}; source commit {manifest["commit"]}; license: ../licenses/Lucide.txt'
        root.insert(0, metadata)
        (folder / (name + ".svg")).write_text(ET.tostring(root, encoding="unicode") + "\n")


def palette(dark):
    return ({"bg": "#1b251e", "paper": "#25322a", "ink": "#edf2e8", "muted": "#b0c0ad", "line": "#405544", "accent": "#8ac49d", "grid": "#65836c"} if dark else
            {"bg": "#f5f8f3", "paper": "#ffffff", "ink": "#253b2d", "muted": "#61765e", "line": "#dce7d9", "accent": "#188451", "grid": "#a6bea9"})


def table(x, y, w, h, colors, highlight=1, columns=4):
    result = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{colors["paper"]}" stroke="{colors["grid"]}" stroke-width="1.3"/>',
              f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h*.24}" rx="4" fill="{colors["accent"]}" opacity=".16"/>']
    if highlight is not None:
        result.append(f'<rect x="{x+w*highlight/columns}" y="{y+h*.28}" width="{w/columns}" height="{h*.69}" fill="{colors["accent"]}" opacity=".16"/>')
    for fraction in (.28, .52, .76):
        result.append(f'<path d="M{x} {y+h*fraction}h{w}" stroke="{colors["grid"]}" stroke-width="1"/>')
    for column in range(1, columns):
        result.append(f'<path d="M{x+w*column/columns} {y}v{h}" stroke="{colors["grid"]}" stroke-width="1"/>')
    return "".join(result)


def sheets(kind, center, y, colors, small=False):
    w, h = (98, 59) if small else (132, 65)
    x = center-w/2
    if kind == "multiple":
        return (table(x+10, y-10, w, h, colors, None) + table(x+5, y-5, w, h, colors, None) + table(x, y, w, h, colors))
    if kind == "split-output":
        mini = 28 if small else 39
        left = center-(3*mini+16)/2
        return "".join(table(left+i*(mini+8), y, mini, h, colors, None, 2) for i in range(3))
    if kind == "lookup-input":
        mini = 69 if small else 90
        return table(center-mini*.78, y-5, mini, h-5, colors, 0, 3) + table(center-mini*.24, y+9, mini, h-5, colors, 0, 3)
    return table(x, y, w, h, colors, 3 if kind == "lookup-output" else 1)


OPERATIONS = [
    {"icon": "split", "title": "拆表", "subtitle": "一表变多表", "input": "一份表格", "action": "选择分组字段", "short": ["选择", "分组字段"], "output": "多份 Excel / ZIP", "in_art": "single", "out_art": "split-output", "note": "按字段分组，各组单独导出"},
    {"icon": "merge", "title": "合表", "subtitle": "多表合一", "input": "多份表格", "action": "按表头对齐列", "short": ["按表头", "对齐列"], "output": "一份合并表", "in_art": "multiple", "out_art": "single", "note": "字段对齐后，预览并导出"},
    {"icon": "search", "title": "Lookup", "subtitle": "关联补充", "input": "主表 + 参照表", "action": "设置匹配与返回列", "short": ["设置匹配", "与返回列"], "output": "补回所需字段", "in_art": "lookup-input", "out_art": "lookup-output", "note": "未匹配的返回单元格保持空白"},
]


def text(x, y, content, color, size=22, anchor="start", weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{content}</text>'


def guide(dark=False, mobile=False):
    colors = palette(dark)
    width, height = (600, 1030) if mobile else (1200, 650)
    title = "三种功能，一眼看懂"
    content = [f'<rect width="{width}" height="{height}" rx="24" fill="{colors["bg"]}"/>']
    content.append(text(36 if mobile else 44, 54, title, colors["ink"], 31 if mobile else 29, weight=600))
    content.append(text(36 if mobile else 44, 94 if mobile else 88, "选文件 · 设字段 · 预览下载", colors["muted"], 22 if mobile else 20))
    if not mobile:
        for x, label in [(330, "输入"), (650, "设置"), (990, "得到")]:
            content.append(text(x, 127, label, colors["muted"], 18, "middle"))
    for index, operation in enumerate(OPERATIONS):
        top = 130+index*279 if mobile else 148+index*154
        content.append(f'<rect x="24" y="{top}" width="{width-48}" height="{260 if mobile else 142}" rx="17" fill="{colors["paper"]}" stroke="{colors["line"]}"/>')
        if mobile:
            content.append(icon(operation["icon"], 48, top+20, 31, colors["accent"]))
            content.append(text(93, top+45, operation["title"], colors["ink"], 29, weight=600))
            subtitle_x = 223 if operation["title"] == "Lookup" else 178
            content.append(text(subtitle_x, top+44, operation["subtitle"], colors["muted"], 20))
            content.append(sheets(operation["in_art"], 111, top+93, colors, True))
            content.append(sheets(operation["out_art"], 489, top+93, colors, True))
            for x in (183, 392):
                content.append(icon("arrow", x, top+111, 26, colors["muted"]))
            for line, label in enumerate(operation["short"]):
                content.append(text(300, top+119+line*29, label, colors["ink"], 23, "middle", 500))
            content.append(text(111, top+191, operation["input"], colors["muted"], 20, "middle"))
            content.append(text(489, top+191, operation["output"], colors["muted"], 20, "middle"))
            content.append(text(300, top+234, operation["note"], colors["muted"], 20, "middle"))
        else:
            content.append(icon(operation["icon"], 51, top+32, 28, colors["accent"]))
            content.append(text(92, top+56, operation["title"], colors["ink"], 27, weight=600))
            content.append(text(51, top+91, operation["subtitle"], colors["muted"], 18))
            content.append(sheets(operation["in_art"], 330, top+19, colors))
            content.append(sheets(operation["out_art"], 990, top+19, colors))
            for x in (451, 799):
                content.append(icon("arrow", x, top+44, 29, colors["muted"]))
            content.append(text(650, top+59, operation["action"], colors["ink"], 25, "middle", 500))
            content.append(text(650, top+93, operation["note"], colors["muted"], 16, "middle"))
            content.append(text(330, top+119, operation["input"], colors["muted"], 21, "middle"))
            content.append(text(990, top+119, operation["output"], colors["muted"], 21, "middle"))
    footer_y = 996 if mobile else 630
    content.append(icon("shield", 39 if mobile else 44, footer_y-18, 22, colors["accent"]))
    content.append(text(74 if mobile else 80, footer_y, "文件仅在浏览器处理，原文件保持不变", colors["muted"], 21 if mobile else 18))
    description = "拆表：一份表格按字段分组，得到多份 Excel 或 ZIP。合表：多份表格按表头对齐，得到一份合并表。Lookup：主表与参照表按匹配字段关联，补回指定列，未匹配保持空白。"
    return f'<svg xmlns="{SVG}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">{description}</desc><g font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif" stroke-linecap="round" stroke-linejoin="round">'+"".join(content)+'</g></svg>\n'


def write_diagrams(output):
    for dark in (False, True):
        for mobile in (False, True):
            name = "guide-" + ("mobile-" if mobile else "") + ("dark" if dark else "light") + ".svg"
            (output / name).write_text(guide(dark, mobile), encoding="utf-8")
