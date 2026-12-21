# 组件库扫描报告

扫描日期：2026-12-14。只读取两个组件库和四张历史画板，没有修改主组件。授权凭证没有写入本 skill。

## 统计

| 项目 | 数量 |
| --- | --- |
| 文件中确认的页面 | 101 |
| 已扫描页面 | 86 |
| 跳过的分隔页和草稿页 | 15 |
| 组件集 | 431 |
| 独立组件 | 183 |
| 组件变体 | 7009 |
| 已记录变体 Key | 1881 |
| 设计变量 | 641（且慢 310，盈米 331） |
| 文字样式 | 102（且慢 52，盈米 50） |
| 颜色样式 | 34 |
| 效果样式 | 16 |
| 缺少描述的已记录组件 | 597 |
| 超出单页上限、未写入索引的组件 | 284 |
| 疑似同名组件集 | 26 |

草稿页只清点了数量，没有放进调用索引。且慢两页分别是 46 个组件集 / 197 个独立组件，以及 19 个组件集 / 14 个独立组件。

未记录的 5128 个变体 Key 留在各组件的 `variantNextOffset`。图标、Logo、头像、步骤条、数据图表、交易下单母版等页面有截断。

历史画板实例：投顾首页 236、策略详情 122、资产页 123、个人中心 44。能对上当前索引的主组件分别是 9、9、10、1。其余是设计文件本地组件，或远程组件尚未收进本次索引。

## 与现有规范的差异

书面规范没有改。下面只列差异。

| 主题 | 现有规范 | Figma 或历史画板 | 处理 |
| --- | --- | --- | --- |
| 间距命名 | `spacing-token.md` 记录 `Layout/x*` 与 `accent/*` | 同一文件另有 `间距` 集合：`space/4` = 16，说明写成页面边距和卡片内边距 | 两套命名都保留在 `variables.json`。不改 `spacing-token.md` |
| 圆角命名 | `radius-token.md` 记录 `Radius/Large 1` = 12 等 | 另有 `radius/md` = 12、`radius/xl` = 20。书面规范没有 20 这一档 | 不把 20 写进 `radius-token.md` |
| 阴影 | `shadow-token.md` 写明源文件没有正式阴影变量，并给了建议值 | 组件库有效果样式「投影/浅、中、重、底栏投影」，参数没有逐条展开 | 建议值保留。效果样式见 `styles.json` |
| 卡片圆角用法 | 卡片优先 `Radius/Large 1`（12）或 `Radius/Large 2`（16） | 策略详情的常见问答、交易规则，以及个人中心菜单卡，圆角是 8 | 待设计师确认。不改卡片规范 |
| 页面边距 | `space/4` 的说明是 16 | 策略详情内容列 x=15，个人中心内容列宽 346、x=15 | 待设计师确认。不改间距规范 |
| 主按钮尺寸 | `button-system.md` 写 App 主按钮高 48、圆角 24 | 历史画板里的「按钮」实例是 small，且首页圆角开、资产页圆角关 | 待设计师确认。不改按钮规范 |
| 负收益色 | 品牌规范要求金融场景不大面积用绿，没有把负收益写成绿色 | 策略详情的 `-0.29` 读到 `#000000` | 只有一处样本。不写成全站规则 |
| 盈米变量 | 本层 Token 文档服务且慢 | 盈米 7 个集合的 Key 与且慢不同，颜色 263 个 | 盈米值只放在 `variables.json`，不覆盖且慢 Token 文档 |

品牌蓝一致：Figma `brand/brand 600` 的 Light 值是 `#1b88ee`，与 `color-token.md` 和本层主色相同。`Layout/x4` 仍指向 `accent/16px`，与 `spacing-token.md` 一致。

## 未读取页面

文件结构里的页面都已扫描，或已标明为分隔页、草稿页。草稿页只清点了数量，组件没有写入调用索引。

## 疑似重复

- qieman-mobile / app/搜索框：2 个，Key `5a205f3a8a9af588c0a30dfa4c4c96c2cc1a68b5`、`c91b91123f65c24281714d978fc74383e0309e8e`
- qieman-mobile / Avatar：2 个，Key `b6907da642f2642ac128fbb181df94e5be1d9f2a`、`91d5744870b50f4f4f5a9b9da29d718e04345b49`
- qieman-mobile / icon：2 个，Key `4b88477c8caa00677ff7c7bc6580751cd1d6cb1f`、`18abac8ff15d97112178308f334b7abf082966a4`
- qieman-mobile / PC ：2 个，Key `12124bd77590d78f32cb039ffd5f6043e01c74a9`、`57c3a476c8531304027b20c2e9d109e5d58184be`
- qieman-mobile / 二级组件/Tab：2 个，Key `6e49e524c895a1c8c73e6956f64c0432f7318233`、`69ead05eeb6cbcc0430d94a56a368d8baab97cc7`
- qieman-mobile / 导航/导航：2 个，Key `467ba8298d31f7bdc90ca45b6c86725547c91d42`、`1e943e0f8152cd655043162491cab0c6d709ae77`
- qieman-mobile / 底部弹窗主体：2 个，Key `cd4643f05ce5ea41e1ae4f5a1eed331cc801eb5f`、`f09ad50a172b44f2c7820d94fd177dbfa72558d4`
- qieman-mobile / 底部弹窗状态：2 个，Key `8ff74103206a47ac475e4f42b87930fa34053925`、`5bbbac66b51eafb31a383ca9904065b846ffd554`
- qieman-mobile / 底部按钮：2 个，Key `307f45c0b4abf13566e01de947039660ef953ce7`、`46e8c50f7e55001ec511b793497635c784126e49`
- qieman-mobile / 弹窗：2 个，Key `53c7204ba7310da332a97d0018ceaf9c18ad95eb`、`1a235edb5749b809c321c722f2376830738f7c3b`
- qieman-mobile / 悬浮组件：2 个，Key `11a8bd642ca22ea4d1a55c4169ef393474b5eb9c`、`e935f2fa7e8e0b855e116be8720a0c8fbb9af864`
- qieman-mobile / 母版：2 个，Key `a553930273361790f5c1919297115094f2e03e12`、`251d7133fb06cc3fcd53ecc360b43338aa15e7ac`
- qieman-mobile / 母版/icon：3 个，Key `f7e9116ff6935e3e05b4fd68f208d528e40f48b0`、`ade72295502c26d163fe26646ef6855939568cf3`、`85b4689b3adfe9fdad4ee388121dfc2ae52e716e`
- qieman-mobile / 母版/progressBar：2 个，Key `0fb52e62575431d71d1859ae9122a2e04ffc9e68`、`8cc9a5129b881da89ccec4ace040984894a2c66f`
- qieman-mobile / 母版/底部：2 个，Key `10bce863407fc7459b50c16fce5722f4b7740235`、`f0b7229f81014d95b222b409051245798ce71cac`
- qieman-mobile / 母版/悬浮组件：2 个，Key `c106e179d427656e5ed0653fa9320265f4e13629`、`34f2a960ead330482f70d770a69cf7081ee0ce21`
- qieman-mobile / 气泡：2 个，Key `ed281b21fd729b8ed8122ef6bae6e12f2538d9a8`、`3dee393ab46c2f21c2e2656e650355ef6bcbc8f6`
- qieman-mobile / 消息提醒标签：2 个，Key `a80e23032b82dd20274001a8c62b7196c93386bb`、`7bf361d1ff165c1d1d4349da22ec3c6f50eded47`
- yingmi-design-system / Avatar：2 个，Key `16cdaf55d5944911d0d547b87bb3947f7f8d0a00`、`073bac7f903b467e192bcacb22e4ce12b3519d51`
- yingmi-design-system / button：2 个，Key `4fa3d56fc30a8e72dc1f1f93388b58fad14838dd`、`a89d8cbd0d2b598b15b65b3895d8cac84e69f915`
- yingmi-design-system / Component 1：2 个，Key `6f96a00555b6566ae471077362a08ac57cadef3f`、`3b39edfe8a57ecf189676c70f641c0286be3593e`
- yingmi-design-system / Group：2 个，Key `105b3f8a4dc34dea46059a81e9beb03260cfa154`、`0c6dc68eb3711768454a470d505e24f645a83752`
- yingmi-design-system / icon：2 个，Key `51b8ac909ffddbd956e5a56d8ffc48e492e13db7`、`4f0523d13968d99c22b1cc0c78dce37b152fec8c`
- yingmi-design-system / 二级组件/Tab：2 个，Key `3c3413fa9dcc7edf223426212c0e018991960a8b`、`a006108bea0fe30a314752c43ca53d265ce3195d`
- yingmi-design-system / 母版/progressBar：2 个，Key `a96dd16422e11b76de20f03d300a75ff3a47afee`、`219ceb62275d552db3ba1bf0076568fded4a57ad`
- yingmi-design-system / 气泡：2 个，Key `a7f9b3918ef8f6146ad3ad962a38c8de906bc02e`、`813bcf5b80d2162d163aa1fb81a1e8c9abe9809d`

## 本批没有拿到的字段

- 组件节点上的绑定变量：null。变量在集合层级读取。
- 组件节点上的样式引用：null。样式在文件层级读取。
- 盈米变量已导出名称、Key 和各模式的值。引用其他变量的值记为 aliasOf，没有展开成最终色值。
- 变体超过单次上限后的 Key：见各组件的 variantNextOffset。
- 功能描述、使用场景、适用页面写在 inferred，依据是组件名、页面名和变体属性。名称看不出用途时，使用场景为 null。

## 单页读取上限

- qieman-mobile / Icon 图标（`14:5652`）：组件集截断 True，独立组件截断 True。
- qieman-mobile / Logos（`28558:64718`）：组件集截断 True，独立组件截断 False。
- qieman-mobile / Avatar 头像（`0:3615`）：组件集截断 True，独立组件截断 True。
- qieman-mobile / List 列表（`0:4705`）：组件集截断 False，独立组件截断 True。
- qieman-mobile / Dialog 弹窗（`0:6371`）：组件集截断 False，独立组件截断 True。
- qieman-mobile / Steps 步骤条（`28540:132098`）：组件集截断 True，独立组件截断 False。
- qieman-mobile / 页面/数据图表（迁移）（`2656:34955`）：组件集截断 True，独立组件截断 True。
- qieman-mobile / 交易下单-母版（`3701:85980`）：组件集截断 True，独立组件截断 True。
- yingmi-design-system / Steps 步骤条（`28540:132098`）：组件集截断 True，独立组件截断 False。
- yingmi-design-system / Picker 选择器（`3690:75022`）：组件集截断 True，独立组件截断 True。

## 优化建议

- 给已发布组件补描述。当前已记录组件里有 597 个描述为空。
- 同名组件集分开保留了不同 Key，调用前要按页面确认，例如底部按钮、搜索框。
- 按钮、标签、头像这类超大变体矩阵，建议把常用变体标成默认，并写清属性轴含义。
- 页面名里的 Silder、From、mageUploader 建议在组件库里改成 Slider、Form、ImageUploader，索引仍保留现在的原名。
- 交易下单流程页在文件结构里标了已移走，不应当成现行组件来源。
- 且慢和盈米有相同页面结构但 Key 不同，跨库调用不能复用 Key。

## 增量更新

原始页扫描在 `scan-progress/`。下次按未读取页面的 pageId 继续只读扫描，并按 variantNextOffset 补变体 Key，然后重新汇总索引。

## 同步状态

| 项 | 状态 |
| --- | --- |
| 且慢、盈米组件索引 | 已写入 `references/components/components.json` |
| 历史画板映射 | 已写入 `component-mapping.json` |
| 变量与样式原文 | 已写入 `references/tokens/variables.json`、`styles.json` |
| 组件分类、画板布局、页面结构、业务对照 | 已写入 `component-categories.md`、`layout-rules.md`、`page-patterns.md`、`business-rules.md` |
| 逐节点链接与原始扫描 | 已写入 `figma-links.json` 的 `links`、`scan-progress/` |
| 书面 Token 与组件规范 | 未覆盖 |
| 组件节点上的绑定变量和样式引用 | null。变量和样式在文件级目录 |
| 盈米颜色别名 | 保留 `aliasOf`，没有展开成最终色值 |
