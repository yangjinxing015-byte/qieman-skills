# Figma 组件库同步规则

只读组件库，把索引写回本 skill 的 `references/`。不把授权凭证写进仓库。

## 来源

库地址见 [figma-links.json](figma-links.json)。

| 数据 | 写入 | 不写入 |
| --- | --- | --- |
| 组件名、组件集 Key、变体 Key、Node ID、属性、描述、尺寸、Auto Layout、发布状态 | `references/components/components.json` | `SKILL.md` 正文 |
| 调用说明 | `references/components/component-guide.md` | 完整变体表 |
| 历史画板用法 | `references/components/component-mapping.json`、`component-rules.md` | 覆盖 `button-system.md` 等书面规范 |
| 变量和样式原文 | `references/tokens/variables.json`、`styles.json` | 覆盖 `color-token.md` 等已有规范 |
| 扫描范围和差异 | `scan-report.md` | Token、密码 |
| 组件分类 | `references/components/component-categories.md` | 覆盖书面组件规范 |
| 四张画板的边距、页面结构、业务对照 | `layout-rules.md`、`page-patterns.md`、`business-rules.md` | 覆盖 `spacing-token.md`、`button-system.md` |
| 逐节点链接、原始页扫描 | `figma-links.json` 的 `links`、`scan-progress/` | 库来源 `libraries` 不要删 |

组件集 Key 用于 `importComponentSetByKeyAsync`。变体 Key 只在 `variants[].variantKey`。两者不要混用。读不到的字段保持 null，不编造。

## 调用

做且慢或盈米界面时：

1. 从需求判断页面类型，先看 `component-mapping.json` 里有没有同类页面。
2. 按组件名在 `component-guide.md` 检索，只读命中的小节。不要整份载入 `components.json`。
3. 用组件集 Key 和变体名到 Figma 核对。`published` 为 `CURRENT` 或 `CHANGED` 才跨文件调用。`UNPUBLISHED` 不能跨文件调用。
4. 在目标文件创建实例。组件实例和手绘图层的字体、颜色都绑定组件库已有变量。手绘的页面底、卡片、说明文字、描边同样绑定：颜色用语义变量，字体用库内文字样式或字体变量。不写十六进制，不用裸 `fontName`。库里没有对应变量时停下说明，不自造近似色。
5. 用 Auto Layout 排列。模块间距优先对照 `component-rules.md` 和 `spacing-token.md`。两边不一致时停下，按 `scan-report.md` 的差异清单处理，不自行统一。
6. 核对实例的主组件仍指向原 Key。

禁止自行绘制索引里已有的组件。禁止解除实例关联。禁止改组件库里的主组件。禁止编造 Key。

## 增量更新

1. 只读打开 `figma-links.json` 里的库，按页扫描组件集和独立组件。
2. 已有条目用组件集 Key 或独立组件 Key 合并，不另起一套命名。
3. 变体很多时先记属性轴和 `variantNextOffset`，下次再补剩余变体 Key。
4. 变量值与 `references/tokens/*.md` 冲突时，把差异追加到 `scan-report.md`，不改书面规范。
5. 更新 `figma-links.json` 的 `extractedAt`，并在 `references/changelog.md` 追加一条。

搜索结果不能当成完整组件库。未扫到的页面写进 `scan-report.md`，不省略。
