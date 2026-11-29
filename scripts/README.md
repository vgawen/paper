# 论文图与 docx 生成脚本

## 目录

- `make_struct_figs.py`：生成 5 张结构图 SVG（输出到 `docs/图片样张/生成图/`）
- `render_svgs.sh`：把结构图 SVG 转成 1815px 宽的 PNG
- `build_thesis_docx.py`：以 `docs/论文_模板版_2026-11-26.docx` 为模板，把 Markdown 正文重建为 `build/thesis_rebuilt.docx`
- `inject_figures.py`：把结构图与数据图 PNG 注入 docx，输出 `build/thesis_with_figs.docx`
- `clean_svg_text.py`：清理旧 SVG 中的工程注记（备用）
- `index_pages.json`：图索引/表索引的页码映射

## 流程

```bash
python3 scripts/make_struct_figs.py
bash scripts/render_svgs.sh
python3 scripts/build_thesis_docx.py
python3 scripts/inject_figures.py
```

然后用 Word 打开 `build/thesis_with_figs.docx`，更新目录与索引后另存为最终 docx，并导出 PDF。

## 说明

- 模板 docx 路径写在 `build_thesis_docx.py` 顶部的 `SRC`。
- 结构图输出目录为 `docs/图片样张/生成图/`，数据图 PNG 在 `docs/图片样张/生成图/charts/`。
- `make_struct_figs.py` 不依赖 matplotlib；数据图仍使用原有 PNG。
