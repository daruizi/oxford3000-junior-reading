#!/usr/bin/env python3
"""Build the static site for GitHub Pages.

- Generates ``index.html`` (course catalog with search) from lesson metadata.
- Injects a top nav bar and a bottom prev/next pager into every lesson page.

Idempotent: injected blocks are wrapped in ``<!-- site:... -->`` markers and
replaced on each run, so the script can be re-run after adding/editing lessons.

Usage:  python3 scripts/build_site.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "lessons"

# Volume order defines the global reading sequence.
VOLUMES = [
    {"id": "a1", "label": "A1", "series": "Oxford 3000", "desc": "入门 · 900 词头"},
    {"id": "a2", "label": "A2", "series": "Oxford 3000", "desc": "基础 · 800 词头"},
    {"id": "b1", "label": "B1", "series": "Oxford 3000", "desc": "进阶 · 699 词头"},
    {"id": "b2", "label": "B2", "series": "Oxford 3000", "desc": "中高级 · 600 词头"},
    {"id": "b2plus", "label": "B2+", "series": "Oxford 5000", "desc": "高中续编 · 698 新词头"},
    {"id": "c1", "label": "C1", "series": "Oxford 5000", "desc": "高中续编 · 1,280 新词头"},
]

NAV_CSS = """
.site-topnav {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  justify-content: space-between;
  margin: 0 0 16px;
}
.site-topnav a {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: var(--hit-min, 44px);
  gap: 6px;
  text-decoration: none;
  color: var(--text-primary, #1D1D1F);
  font-size: var(--text-ui, 15px);
  font-weight: 600;
  padding: 8px 16px;
  border-radius: var(--radius-pill, 999px);
  border: 1px solid var(--border-subtle, #E5E5EA);
  background: var(--bg-surface, #FFFFFF);
  box-shadow: var(--shadow-xs, 0 1px 2px rgba(0, 0, 0, 0.03));
  transition: background-color 0.16s, color 0.16s, border-color 0.16s;
}
.site-topnav a:hover {
  background: var(--accent-soft, #EDF4FC);
  border-color: var(--accent-border, #C2DCF8);
  color: var(--accent, #0062CC);
}
.site-topnav .tn-side {
  display: flex;
  gap: 8px;
}
.site-topnav .tn-disabled {
  opacity: 0.42;
  pointer-events: none;
  box-shadow: none;
}
.site-pager {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-top: 28px;
}
.site-pager a {
  display: block;
  min-height: 48px;
  text-decoration: none;
  background: var(--bg-surface, #FFFFFF);
  border: 1px solid var(--border-subtle, #E5E5EA);
  border-radius: var(--radius-md, 12px);
  padding: 18px 22px;
  box-shadow: var(--shadow-xs, 0 1px 2px rgba(0, 0, 0, 0.03));
  color: var(--text-primary, #1D1D1F);
  transition: border-color 0.16s, box-shadow 0.16s;
}
.site-pager a:hover {
  border-color: var(--accent-border, #C2DCF8);
  box-shadow: var(--shadow-md, 0 4px 14px rgba(0, 0, 0, 0.06));
}
.site-pager a:hover .pg-title {
  color: var(--accent, #0062CC);
}
.site-pager .pg-dir {
  display: block;
  font-size: var(--text-xs, 13px);
  color: var(--text-secondary, #515154);
  font-weight: 600;
}
.site-pager .pg-title {
  display: block;
  font-size: var(--text-body, 17px);
  font-weight: 650;
  color: var(--text-primary, #1D1D1F);
  margin-top: 4px;
  line-height: 1.45;
  transition: color 0.16s;
}
.site-pager .pg-next {
  text-align: right;
}
.site-pager .pg-home {
  grid-column: 1 / -1;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 12px 20px;
}
.site-pager .pg-home .pg-title {
  margin-top: 0;
}
.site-pager .pg-empty {
  visibility: hidden;
}
@media (max-width: 640px) {
  .site-pager {
    grid-template-columns: 1fr;
  }
  .site-pager .pg-next {
    text-align: left;
  }
  .site-pager .pg-empty {
    display: none;
  }
}
""".strip()


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def lesson_meta(path, vol):
    s = path.read_text(encoding="utf-8")
    h1 = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)
    zh = re.search(r'<span class="zh-title">(.*?)</span>', h1, re.S)
    en = strip_tags(re.sub(r'<span class="zh-title">.*?</span>', "", h1, flags=re.S))
    zh = strip_tags(zh.group(1)).strip("（）()") if zh else ""
    num = int(re.search(r"lesson(\d+)\.html", path.name).group(1))
    unit = re.search(r"单元：([^<]*)", s)
    kind = re.search(r"课型：([^<]*)", s)
    unit = strip_tags(unit.group(1)) if unit else ""
    unit_m = re.match(r"(.*?)（(.*)）$", unit)
    lead = re.search(r'<p class="lead">(.*?)</p>', s, re.S)
    return {
        "vol": vol["id"],
        "volLabel": vol["label"],
        "series": vol["series"],
        "num": num,
        "en": en,
        "zh": zh,
        "unitEn": unit_m.group(1).strip() if unit_m else unit,
        "unitZh": unit_m.group(2).strip() if unit_m else "",
        "kind": strip_tags(kind.group(1)) if kind else "",
        "lead": strip_tags(lead.group(1)) if lead else "",
        "href": f"lessons/{vol['id']}/{path.name}",
        "path": path,
    }


def short_label(m):
    return f"{m['volLabel']} · Lesson {m['num']}"


def remove_block(s, name):
    return re.sub(rf"\n<!-- site:{name}:start -->\n.*?\n<!-- site:{name}:end -->\n", "", s, flags=re.S)


def block(name, body):
    return f"\n<!-- site:{name}:start -->\n{body}\n<!-- site:{name}:end -->\n"


def inject(m, prev, nxt):
    s = m["path"].read_text(encoding="utf-8")
    for name in ("head", "topnav", "pager"):
        s = remove_block(s, name)

    index = f"../../index.html#{m['vol']}"
    desc = html.escape(f"{m['series']} 精读 · {short_label(m)} · {m['en']}（{m['zh']}）。{m['lead']}"[:160])
    head = (f'<meta name="description" content="{desc}">\n'
            f'<meta property="og:title" content="{html.escape(short_label(m) + " · " + m["en"])}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            f"<style>\n{NAV_CSS}\n</style>")
    s = s.replace("</head>", block("head", head) + "</head>", 1)

    def rel(o):
        return f"../{o['vol']}/{o['path'].name}"

    def link(o, text, cls=""):
        if not o:
            return f'<a class="tn-disabled{cls}" aria-disabled="true">{text}</a>'
        return f'<a href="{rel(o)}" title="{html.escape(short_label(o) + " · " + o["en"])}">{text}</a>'

    topnav = (f'<nav class="site-topnav no-print" aria-label="课程导航">\n'
              f'<a href="{index}">☰ 课程目录</a>\n'
              f'<span class="tn-side">{link(prev, "‹ 上一课")}{link(nxt, "下一课 ›")}</span>\n'
              f"</nav>")
    s = s.replace('<div class="container">', '<div class="container">' + block("topnav", topnav), 1)

    def card(o, direction, cls):
        if not o:
            return f'<span class="{cls} pg-empty"></span>'
        return (f'<a class="{cls}" href="{rel(o)}"><span class="pg-dir">{direction.format(short_label(o))}</span>'
                f'<span class="pg-title">{html.escape(o["en"])}（{html.escape(o["zh"])}）</span></a>')

    pager = (f'<nav class="site-pager no-print" aria-label="上一课 / 下一课">\n'
             f'{card(prev, "‹ 上一课 · {}", "pg-prev")}\n{card(nxt, "下一课 · {} ›", "pg-next")}\n'
             f'<a class="pg-home" href="{index}"><span class="pg-title">☰ 返回课程目录</span></a>\n'
             f"</nav>")
    s = s.replace('<footer class="page-footer">', block("pager", pager) + '<footer class="page-footer">', 1)
    m["path"].write_text(s, encoding="utf-8")


def build_index(all_meta):
    data = [{k: v for k, v in m.items() if k not in ("path", "lead")} for m in all_meta]
    vols = []
    for v in VOLUMES:
        n = sum(1 for m in all_meta if m["vol"] == v["id"])
        vols.append({**v, "count": n})
    tpl = (ROOT / "scripts" / "index_template.html").read_text(encoding="utf-8")
    out = (tpl.replace("/*__LESSONS__*/[]", json.dumps(data, ensure_ascii=False))
              .replace("/*__VOLUMES__*/[]", json.dumps(vols, ensure_ascii=False))
              .replace("__TOTAL__", str(len(all_meta))))
    (ROOT / "index.html").write_text(out, encoding="utf-8")


def main():
    all_meta = []
    for v in VOLUMES:
        files = sorted((LESSONS / v["id"]).glob("lesson*.html"),
                       key=lambda p: int(re.search(r"(\d+)", p.name).group(1)))
        vol_meta = [lesson_meta(p, v) for p in files]
        for i, m in enumerate(vol_meta):
            prev = vol_meta[i - 1] if i > 0 else None
            nxt = vol_meta[i + 1] if i + 1 < len(vol_meta) else None
            inject(m, prev, nxt)
        all_meta += vol_meta
    build_index(all_meta)
    print(f"Built index.html and nav for {len(all_meta)} lessons.")


if __name__ == "__main__":
    main()
