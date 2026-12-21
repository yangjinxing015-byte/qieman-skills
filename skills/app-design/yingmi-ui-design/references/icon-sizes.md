# 图标尺寸

来源：盈米 UI 设计规范 Icon 变量。PC 与 App 共用这一套，不按端拆分。

名字就是边长。图标是正方形，宽和高都用这一档。Icon font 把同一值写到 `font-size`，并设 `line-height: 1`。

CSS 变量：`icon/{尺寸}` → `--icon-{尺寸}`。例：`icon/24` → `--icon-24`。

只使用下表。不写 13、15、26 这类未登记尺寸。

| Token | 值 |
|-------|---:|
| icon/12 | 12px |
| icon/14 | 14px |
| icon/16 | 16px |
| icon/18 | 18px |
| icon/20 | 20px |
| icon/22 | 22px |
| icon/24 | 24px |
| icon/28 | 28px |
| icon/32 | 32px |
| icon/36 | 36px |
| icon/48 | 48px |

图标颜色仍走色彩 token，不用这张表。页面上的图标用 `foreground/*`，铺在实色上的图标用 `onbackground/*`。

```css
:root {
  --icon-12: 12px;
  --icon-14: 14px;
  --icon-16: 16px;
  --icon-18: 18px;
  --icon-20: 20px;
  --icon-22: 22px;
  --icon-24: 24px;
  --icon-28: 28px;
  --icon-32: 32px;
  --icon-36: 36px;
  --icon-48: 48px;
}

.icon {
  width: var(--icon-24);
  height: var(--icon-24);
  font-size: var(--icon-24);
  line-height: 1;
}
```
