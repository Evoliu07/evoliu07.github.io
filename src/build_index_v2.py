"""
生成个人主页（浅色 / 深色双主题，默认跟随系统）与联系页。

- 页面模板：src/index_redesign.html（占位符 __PAGE_UPDATED__ = 构建日期）
- 输出：根目录 index.html（GitHub Pages 实际发布路径）与 evo-site/index.html（兼容旧路径）
- 联系页仍由 src/contact_template.html 生成
- 每日数据更新工作流会调用本脚本，因此页面内容由模板构建，不手改 index.html

用法：python src/build_index_v2.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import ROOT, log_line, now_cst  # noqa: E402

TEMPLATE = HERE / "index_redesign.html"
EMAIL = "lbt2238516944@163.com"
CLOUD_CONFIG = {
    "endpoint": "https://boting-portfolio.app.workbuddy.host",
    "publishableKey": "wbpk_DS2QvHJ5JtCoa6o0UckLhW_YIEhhz0TFVtIbc9hJrEMHyYylamVfo44",
}


def build_contact_page(email: str) -> str:
    tpl = (HERE / "contact_template.html").read_text(encoding="utf-8")
    return (tpl.replace("__EMAIL__", email)
               .replace("__CLOUD_CONFIG__", json.dumps(CLOUD_CONFIG, ensure_ascii=False)))


def main() -> None:
    template = TEMPLATE.read_text(encoding="utf-8")
    if "__PAGE_UPDATED__" not in template:
        raise SystemExit("模板缺少 __PAGE_UPDATED__ 占位符")
    updated = now_cst().strftime("%Y.%m.%d")
    html = template.replace("__PAGE_UPDATED__", updated)

    for out in (ROOT / "index.html", ROOT / "evo-site" / "index.html"):
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")

    contact_html = build_contact_page(EMAIL)
    for out in (ROOT / "contact.html", ROOT / "evo-site" / "contact.html"):
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(contact_html, encoding="utf-8")

    log_line(f"主页已生成：index.html（{len(html.encode('utf-8')) / 1024:.0f} KB，双主题 + 交互）")
    log_line(f"联系我：contact.html（{len(contact_html.encode('utf-8')) / 1024:.0f} KB）")
    log_line(f"  页面更新：{updated} · 模板：src/index_redesign.html")


if __name__ == "__main__":
    main()
