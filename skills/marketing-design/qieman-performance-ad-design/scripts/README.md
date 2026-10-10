# 可执行程序化合成

`compose_ad.py` 使用 Pillow，支持 PNG/SVG 官方 Logo（SVG 需 cairosvg），支持 TTF/OTF 指定字体。不内置或分发任何字体。脚本在纯净背景上一次性绘制 Logo + 文案，避免 AI 图中文字和商标失真。示例：

```bash
python scripts/compose_ad.py \
  --background background_9x16.png \
  --logo '/path/to/qieman-ui-design/assets/logos/组合logo/盈米且慢logo-white.svg' \
  --font '/path/to/已确认授权的阿里巴巴普惠体.ttf' \
  --copy copy.json --output output_720x1280.png --theme dark
```

文案 `copy.json` 格式示例在 `examples/copy.template.json`。字段只承载用户已给的完整原文。项目自身不携带 Logo 和字体二进制文件：由实际部署机器从关联 Skill 中读取，或显式指定路径。Logo 遇到乱码目录名时，可从 UI Skill 实际目录查找，但必须核实是“官方联合 Logo”原始文件。

脚本能核验：输入文件存在、图片比例、Logo比例、文本不溢出、指定尺寸与文案非空/来源清单。**不能自动证明**字体商用授权、图片生成内容无伪字、金融合规通过，需再人工复核。
