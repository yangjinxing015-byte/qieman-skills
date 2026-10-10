# qieman-performance-ad-design

**广告投放 Skill（视觉母题库与稳定合成版）**

放置于 `skills/marketing-design/qieman-performance-ad-design/`，可覆盖旧版同名文件夹。

## 关键升级
- 增加“国际象棋、指南针、沙漏、天平、放大镜、资产配置”等金融高级视觉隐喻，避免反复出现蓝底+圆环+光轨/上涨箭头。
- 强化“一张海报一个主体、内容为主题服务”、文字可变色但不得变形。
- 尺寸严格 9:16 / 16:9；文案逐字、Logo官方联合素材只用一处。
- 增加 `scripts/compose_ad.py` 可执行合成脚本与 JSON 文案输入样例；不再仅靠提示词声称自动调用Logo。

## 依赖
- `skills/app-design/qieman-ui-design` 官方 Logo（外部引用，不复制）
- 有权商用的阿里巴巴普惠体字体文件（外部引用，不复制）
- Python + Pillow，处理 SVG 时需 cairosvg

如缺依赖或不能证实素材来源，必须报告，不得交付伪造标志/变形字的所谓正式稿。
