# 微账本 Design System v1.0

> 基于当前代码实际状态提取 + 规范化。最后更新：2026-06-06。

---

## 0. 产品基因

### 产品气质
**"安静的工具"** — 不喧哗、不花哨、不多余。用户打开是为了"记一笔"，不是来逛的。

### 目标用户
微商、实体店主、社区团购团长。特征：
- 非技术用户，不熟悉复杂软件
- 操作场景碎片化（聊天中途切过来花 15 秒记录）
- 核心诉求：快、准、不出错

### 核心使用场景
微信聊天接到订单 → 切到小程序 → 15 秒内记录 → 回到聊天。晚上回家看统计了解今天赚了多少。

这决定了：
- 信息层级必须极清晰（扫一眼就能获取关键数据）
- 操作路径必须最短（首页直接可"记一笔"）
- 不需要任何装饰性元素（用户不是来欣赏设计的）

---

## 1. 设计原则

| 原则 | 含义 | 检验标准 |
|------|------|---------|
| **高效至上** | 最少操作步骤，最大信息密度 | 首页 → 记一笔 ≤ 2 步 |
| **清晰可辨** | 所有信息一目了然 | 字号 ≥ 12px，对比度 ≥ 4.5:1 |
| **安静克制** | 颜色只用于传达信息，不用于装饰 | 页面不超过 3 种彩色 |
| **一致可靠** | 相同元素始终有相同的视觉表现 | 圆角统一、间距统一、字号梯级统一 |

---

## 2. 色彩系统

### 色板

| Token | 色值 | 用途 |
|-------|------|------|
| `--color-primary` | `#60A5FA` | 主按钮、导航栏、TabBar选中态、链接文字 |
| `--color-primary-hover` | `#3B82F6` | 按钮按下态 |
| `--color-primary-light` | `#DBEAFE` | 浅蓝背景（客户头像、统计图标） |
| `--color-primary-bg` | `#EFF6FF` | 今日横幅/统计概览背景 |
| `--color-primary-border` | `#BFDBFE` | 横幅边框 |
| `--color-primary-text` | `#1E40AF` | 横幅内大数字 |
| `--color-primary-text-sec` | `#3B82F6` | 横幅内辅助文字 |

| `--color-bg` | `#F1F5F9` | 页面背景 |
| `--color-surface` | `#FFFFFF` | 卡片背景 |
| `--color-border` | `#E2E8F0` | 卡片边框、输入框边框、分割线 |

| `--color-text` | `#475569` | 正文、标题、重要数字 |
| `--color-text-sec` | `#94A3B8` | 辅助说明、占位符、日期 |
| `--color-text-hint` | `#64748B` | 较不重要的文字 |

| `--color-pending` | `#D97706` | 待发货标签文字 |
| `--color-pending-bg` | `#FFFBEB` | 待发货标签背景 |
| `--color-shipped` | `#4F46E5` | 已发货标签文字 |
| `--color-shipped-bg` | `#EEF2FF` | 已发货标签背景 |
| `--color-completed` | `#059669` | 已完成标签文字 |
| `--color-completed-bg` | `#ECFDF5` | 已完成标签背景 |

| `--color-warning` | `#B45309` | 预警横幅文字 |
| `--color-warning-bg` | `#FFFBEB` | 预警横幅背景 |
| `--color-warning-border` | `#FCD34D` | 预警横幅边框 |
| `--color-danger` | `#B91C1C` | 到期提醒文字 |
| `--color-danger-bg` | `#FEF2F2` | 到期提醒背景 |
| `--color-danger-border` | `#FECACA` | 到期提醒边框 |

| `--color-pro-card` | `#334155` | 专业版卡片背景（产品气质：稳重 ≠ 炫酷） |
| `--color-pro-badge` | `#4338CA` | 专业版用量文字 |

### 用色规则

- **适用场景**：主色 `--color-primary` 用于可交互元素（按钮、链接、选中的Tab）。彩色标签只用于订单状态。
- **不要**：给卡片加彩色背景（除专业版卡片外）。不要用主色做纯装饰（如分割线、图标底色）。
- **当前不一致**：`stats.js` 中 `statusDist` 的颜色数组使用旧色值 `['#FF9500', '#4facfe', '#34C759']`，与 WXSS 中定义的状态标签颜色不匹配。

---

## 3. 字体系统

### 字号梯级

| Token | 大小 | 用途 | 适用场景 |
|-------|------|------|---------|
| `--text-xs` | `10px` | 极小：柱状图日期标签 | 仅用于图表，不用于正文 |
| `--text-sm` | `12px` | 辅助：列表日期、标签说明 | 客户列表元信息、统计标签 |
| `--text-base` | `14px` | 正文：表单标签、详情标签、卡片文字 | 所有正文、输入框、标签 |
| `--text-md` | `16px` | 强调：订单商品名、客户名、按钮 | 列表标题、section标题 |
| `--text-lg` | `18px` | 重要数字：订单金额 | 仅用于列表中的金额 |
| `--text-xl` | `20px` | 大数字：本月统计数 | 统计卡片数字 |
| `--text-2xl` | `22px` | 超大数字：月度概览、专业版标题 | 统计页数字、mine 页标题 |
| `--text-3xl` | `28px` | 首页数字：今日收入/订单 | 仅用于首页横幅 |

### 字重

| Token | 值 | 用途 |
|-------|-----|------|
| `--font-normal` | `400` | 正文、标签文字 |
| `--font-medium` | `500` | 输入框标签、次要标题 |
| `--font-semibold` | `600` | 列表标题、按钮文字 |
| `--font-bold` | `700` | 所有数字（今日/本月/金额等） |

### 字体族
系统字体栈：`-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', sans-serif`

- **适用场景**：全文使用这个栈，不需引入 Web Font。
- **不要**：混用不同字体族。不要引入 Google Fonts（小程序不支持外部字体加载）。

### 排版规则

- 行高始终 `1.5`（全局默认）
- 中文与数字之间不需要额外空格 — 用 `¥` 前缀自然分隔
- **适用场景**：所有文字内容
- **不要**：正文小于 `12px`（`10px` 仅限图表标签）

---

## 4. 间距与栅格

### 基础单位：4px

| Token | 值 | 用途 |
|-------|-----|------|
| `--space-xs` | `4px` | 极小间隙：标签内边距 |
| `--space-sm` | `8px` | 小间隙：列表项内部间距、图标与文字间距 |
| `--space-md` | `12px` | 中间隙：卡片间距、表单项间距 |
| `--space-lg` | `16px` | 大间隙：页面内边距、卡片内边距 |
| `--space-xl` | `20px` | 间距：详情页操作区顶部 |
| `--space-2xl` | `24px` | 特大：横幅/概览区内边距 |

### 页面布局

```
┌────────────────────────────┐
│  ← 16px 外边距             │
│  ┌──────────────────────┐  │
│  │  today-banner         │  │
│  └──────────────────────┘  │
│  ← 14px 卡片间距          │
│  ┌──────────────────────┐  │
│  │  card                 │  │
│  └──────────────────────┘  │
│  ← 12px 卡片间距          │
│  ┌──────────────────────┐  │
│  │  card                 │  │
│  └──────────────────────┘  │
└────────────────────────────┘
```

### 规则

- **适用场景**：所有页面使用 `.container { padding: 16px; }` 作为页面外边距。卡片之间统一 `margin-bottom: 12px`。
- **不要**：在不同页面使用不同的页面外边距。不要用 `px` 定义间距（始终用 4 的倍数）。
- **当前不一致**：首页今日横幅 `margin-bottom: 14px`（不是 4 的倍数），应改为 `12px`。

---

## 5. 圆角、边框、阴影

### 圆角

| Token | 值 | 适用场景 | 不要 |
|-------|-----|---------|------|
| `--radius-sm` | `10px` | 按钮、输入框 | 不要小于 8px |
| `--radius-md` | `12px` | 卡片、picker | — |
| `--radius-lg` | `16px` | 横幅、概览区 | — |
| `--radius-full` | `50%` | 圆形元素（FAB、头像） | 非圆形场景不要用 |

### 边框

- 卡片：`1px solid #E2E8F0`
- 横幅：`1px solid #BFDBFE`
- 输入框默认：`1px solid #E2E8F0`
- 输入框聚焦：边框色变为 `#60A5FA`
- **适用场景**：用边框区分层级，而不是阴影
- **不要**：同一元素同时用粗边框 + 深阴影（二选一）

### 阴影

- 仅 FAB 悬浮按钮使用：`0 2px 8px rgba(59,130,246,0.25)`
- **适用场景**：仅用于需要表达"浮在内容上方"的固定按钮
- **不要**：给卡片加阴影（已通过边框区分层级）。不要有多层阴影。

### 当前不一致

| 问题 | 位置 | 修复 |
|------|------|------|
| 圆角值过多 | 全局 | 统一为 10/12/16/50% 四档 |
| 横幅 margin 用 14px | `index.wxss:7` | 改为 12px |
| 柱状图圆角用 4px | `stats.wxss:29` | 柱状图顶部圆角可保留 4px（属于图表组件，不参与组件圆角体系） |

---

## 6. 核心组件规范

### 6.1 卡片 `.card`

```css
.card {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
  border: 1px solid #E2E8F0;
}
```

- **适用场景**：所有信息容器（列表项、详情、表单、设置）
- **不要**：卡片内嵌套卡片。不要用卡片包裹单个按钮（按钮自身就是可交互元素）。

### 6.2 主按钮 `.btn-primary`

```css
.btn-primary {
  background: #60A5FA;
  color: #FFFFFF;
  border-radius: 10px;
  padding: 14px 24px;
  font-size: 15px;
  font-weight: 600;
}
.btn-primary:active { background: #3B82F6; }
```

- **适用场景**：主要操作（保存订单、确认升级）
- **不要**：一个页面出现两个主按钮（违反"一个页面一个主操作"原则）。不要用主色做次要按钮。

### 6.3 次按钮 `.btn-outline`

```css
.btn-outline {
  background: #FFFFFF;
  color: #60A5FA;
  border: 1.5px solid #60A5FA;
  border-radius: 10px;
  padding: 14px 24px;
  font-size: 15px;
}
```

- **适用场景**：次要操作（标记发货、编辑订单）。可并列多个。
- **不要**：用次按钮做主要操作。不要用 outline 按钮做危险操作（用 `.btn-danger`）。

### 6.4 危险按钮 `.btn-danger`

```css
.btn-danger {
  background: #EF4444;
  color: #FFFFFF;
  border-radius: 10px;
  padding: 14px 24px;
  font-size: 15px;
  font-weight: 600;
}
```

- **适用场景**：不可逆操作（删除、重置数据）
- **不要**：用危险色做"取消"按钮（取消是中性操作，用次按钮）。

### 6.5 输入框 `.input-field`

```css
.input-field {
  height: 46px;
  padding: 0 14px;
  border: 1px solid #E2E8F0;
  border-radius: 10px;
  font-size: 14px;
  background: #F8FAFC;
  color: #475569;
}
.input-field:focus {
  border-color: #60A5FA;
  background: #FFFFFF;
}
```

- **适用场景**：所有文本输入、数字输入
- **状态**：默认灰底 `#F8FAFC` → 聚焦变白底蓝边框
- **不要**：用 placeholder 代替 label（始终有 label）。多行文本 `textarea` 高度固定 80px。

### 6.6 搜索栏 `.search-bar`

搜索栏内的输入框用胶囊形状（`border-radius: 21px`，高度 `42px`），白色底。

- **适用场景**：订单列表、客户列表顶部搜索
- **不要**：在不需要搜索的页面放搜索栏。搜索栏不要和标题抢视觉权重。

### 6.7 筛选标签 `.filter-tabs`

```css
.filter-tab {
  padding: 7px 18px;
  border: 1px solid #E2E8F0;
  border-radius: 20px;
  font-size: 13px;
  color: #64748B;
}
.filter-tab.active {
  background: #60A5FA;
  border-color: #60A5FA;
  color: #FFFFFF;
}
```

- **适用场景**：订单状态筛选（全部/待发货/已发货/已完成）
- **交互**：横向滚动，选中态切换带 150ms transition
- **不要**：超过 5 个筛选选项（会溢出）。

### 6.8 状态标签 `.tag-{status}`

- `.tag-pending`：琥珀色文字 `#D97706` + 淡黄底 `#FFFBEB`
- `.tag-shipped`：靛蓝文字 `#4F46E5` + 淡紫底 `#EEF2FF`
- `.tag-completed`：翠绿文字 `#059669` + 淡绿底 `#ECFDF5`

- **适用场景**：订单状态显示
- **不要**：用纯色底（status 的彩色饱和度要低）。不要把 status 标签做成按钮。

### 6.9 空状态 `.empty-state`

居中对齐，灰色文字 `#94A3B8`，提供引导操作链接。

- **适用场景**：列表无数据时
- **不要**：空状态只放文字不放行动引导（至少给"去记一笔"链接）。

### 6.10 告警横幅 `.warning-banner` / `.danger-banner`

```css
.warning-banner {
  background: #FFFBEB;        /* 黄底 */
  border: 1px solid #FCD34D;
  border-radius: 10px;
  padding: 12px 16px;
}
.danger-banner {
  background: #FEF2F2;        /* 红底 */
  border: 1px solid #FECACA;
}
```

- **适用场景**：免费版用量预警（warning）、专业版到期提醒（danger）
- **不要**：用 warning 色表示成功信息。同一页面堆积多个横幅。

### 6.11 弹窗 `.modal-*`

```css
.modal-mask { background: rgba(0,0,0,0.45); }
.modal-card { width: 300px; border-radius: 16px; padding: 28px 24px 20px; }
```

- **适用场景**：升级确认、重要提示
- **交互**：点击遮罩关闭、必须有明显的关闭按钮
- **不要**：弹窗内放超过 2 个操作按钮

### 6.12 FAB 悬浮按钮 `.fab`

```css
.fab {
  position: fixed; bottom: 80px; right: 24px;
  width: 52px; height: 52px;
  background: #60A5FA; border-radius: 50%;
  box-shadow: 0 2px 8px rgba(59,130,246,0.25);
}
```

- **适用场景**：订单列表页快速新增
- **不要**：和 TabBar 重叠。多个页面放 FAB（仅订单列表页需要）。

### 6.13 导航栏 & TabBar

由 `app.json` 统一定义：
- 导航栏：`#60A5FA` 底 + 白字，标题"微账本"
- TabBar：白底 + 灰色 `#94A3B8` 未选中 / 蓝色 `#60A5FA` 选中
- 5 个 Tab：首页、统计、订单、客户、我的
- 图标：PNG 格式，81×81px，几何线条风格

---

## 7. 状态规范

### 交互状态

| 状态 | 按钮 | 输入框 | 筛选标签 | 列表项 |
|------|------|--------|---------|--------|
| 默认 | `#60A5FA` | `#F8FAFC` 灰底 | 白底灰边框 | 白底 |
| 悬停/按下 | `#3B82F6` | `#FFF` 白底蓝边框 | 蓝底白字 | 微信无 hover |
| 禁用 | 透明度 0.4 | 灰底不可编辑 | — | — |
| 加载中 | 按钮文字变"保存中..." | — | — | — |

### 加载状态

- 页面加载：`wx.showLoading({ title: '加载中...' })`
- 提交中：按钮 disabled + 文字变为"保存中..."
- **不要**：长时间 loading 无提示（超过 1s 必须有）。不要用空白页面代替加载态。

### 空状态

- 列表为空：显示"暂无订单" + 引导链接"去记一笔 →"
- 统计无数据：显示"该月暂无数据"
- **不要**：空状态用技术性文案（如"No data"、"0 results"）

### 错误状态

- 网络失败：`wx.showToast({ title: '加载失败', icon: 'none' })`
- 表单校验失败：`wx.showToast` 提示具体原因
- **当前缺失**：缺乏重试按钮。建议在空状态区域增加"重试"操作。

---

## 8. 图标/插画规范

### TabBar 图标

- 格式：PNG，81×81px
- 风格：几何线条，纯色填充，无渐变无阴影
- 当前图标均为 Python 生成的几何形状（小屋、柱状图、文档、双人、单人）

### 列表/详情图标

- 客户头像：圆形，`#DBEAFE` 浅蓝底 + `#60A5FA` 蓝色首字母文字
- 统计图标：小方块，浅蓝/浅绿纯色背景

### 规则

- **适用场景**：用客户姓名首字母做头像。用纯色方块做模块图标。
- **不要**：用 emoji 做功能性图标（如 📋 💰）。不用渐变色做图标背景。

---

## 9. 文案语气规范

### 原则

- **直接、有用、不啰嗦**：用户来记账的，不是来读文案的
- **中文优先**：所有界面文字用简体中文
- **主动语态**："记一笔"、"标记已发货"，不说"您可以在此处记录订单"

### 各场景文案

| 场景 | ✅ 用 | ❌ 不用 |
|------|------|--------|
| CTA | 记一笔、保存订单、立即升级 | 点击这里、提交表单、现在就去 |
| 空状态 | 暂无订单 / 新增订单时会自动创建客户 | No data / 列表为空 |
| 预警 | 已用 45/50 条，即将达到免费版上限 | 您的订单数量已达到限制阈值 |
| 错误 | 保存失败，请重试 | 系统错误，请联系管理员 |
| 专业版 | 无限订单 · 尽情使用 | Unlimited access to all features |

### 规则

- **适用场景**：所有面对用户的文字
- **不要**：用英文单词（除了 ¥ 符号）。用技术术语（如"openid"）面对普通用户—用"用户ID"代替。

---

## 10. 设计红线

以下行为**任何时候都不允许**：

| # | 红线 | 原因 |
|---|------|------|
| 1 | 页面出现超过 3 种彩色（主蓝 + 状态色不算） | 微账本是安静的工具 |
| 2 | 用渐变色 | Flat Design 原则，当前 0 处渐变 ✅ |
| 3 | 正文小于 12px | 目标用户年龄跨度大，需保障可读性 |
| 4 | 用 emoji 做功能图标 | 跨平台不一致，无法控制颜色 |
| 5 | 内联 style 写颜色 | 必须通过 WXSS class，保证可维护性 |
| 6 | 同一页面两个主按钮 | 违反"一个页面一个主操作" |
| 7 | 卡片内嵌套卡片 | 层级混乱 |
| 8 | 用红色显示金额 | 红色=危险/删除，金额用正文色 `#475569` |

---

## 11. 当前代码中的不一致清单

审核中发现以下不一致，需逐步修复：

| # | 位置 | 问题 | 严重度 |
|---|------|------|--------|
| 1 | `stats.js:113` | `statusDist` 颜色数组 `['#FF9500', '#4facfe', '#34C759']` 与 WXSS 状态标签色 `#D97706/#4F46E5/#059669` 不一致 | 中 |
| 2 | `order-list.wxml:31` | 空状态链接硬编码 `color:#4facfe`（旧主色） | 中 |
| 3 | `stats.wxml:37` | 柱状图硬编码 `#4facfe`（旧主色） | 中 |
| 4 | `stats.wxml:60` | 空状态链接硬编码 `color:#4facfe`（旧主色） | 中 |
| 5 | `customer-list.wxml:19` | 空状态文字硬编码 `color:#999` | 低 |
| 6 | `mine.wxml:40` | 审核模式文字硬编码 `color:#999` | 低 |
| 7 | `index.wxss:7` | 横幅 `margin-bottom: 14px` 不是 4 的倍数 | 低 |
| 8 | `stats.js:7` | `selectedYear: 2026` 写死年份 | 低 |

---

## 12. Design Tokens

### CSS Variables（可直接用于 WXSS）

```css
/* 放入 app.wxss 顶部 */
page {
  /* 主色 */
  --color-primary: #60A5FA;
  --color-primary-hover: #3B82F6;
  --color-primary-light: #DBEAFE;
  --color-primary-bg: #EFF6FF;
  --color-primary-border: #BFDBFE;
  --color-primary-text: #1E40AF;

  /* 中性色 */
  --color-bg: #F1F5F9;
  --color-surface: #FFFFFF;
  --color-border: #E2E8F0;
  --color-text: #475569;
  --color-text-sec: #94A3B8;
  --color-text-hint: #64748B;

  /* 状态色 */
  --color-pending: #D97706;
  --color-pending-bg: #FFFBEB;
  --color-shipped: #4F46E5;
  --color-shipped-bg: #EEF2FF;
  --color-completed: #059669;
  --color-completed-bg: #ECFDF5;

  /* 语义色 */
  --color-warning: #B45309;
  --color-warning-bg: #FFFBEB;
  --color-warning-border: #FCD34D;
  --color-danger: #B91C1C;
  --color-danger-bg: #FEF2F2;
  --color-danger-border: #FECACA;

  /* 字号 */
  --text-xs: 10px;
  --text-sm: 12px;
  --text-base: 14px;
  --text-md: 16px;
  --text-lg: 18px;
  --text-xl: 20px;
  --text-2xl: 22px;
  --text-3xl: 28px;

  /* 间距 */
  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 12px;
  --space-lg: 16px;
  --space-xl: 20px;
  --space-2xl: 24px;

  /* 圆角 */
  --radius-sm: 10px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-full: 50%;

  /* 字重 */
  --font-normal: 400;
  --font-medium: 500;
  --font-semibold: 600;
  --font-bold: 700;
}
```

### 用于 stats.js 的状态颜色常量

```javascript
// 与 WXSS 中的 .tag-{status} 保持一致
const STATUS_COLORS = {
  pending:   '#D97706',   // 待发货 — 琥珀
  shipped:   '#4F46E5',   // 已发货 — 靛蓝
  completed: '#059669'    // 已完成 — 翠绿
};
```

### Tailwind 对应参考

| Token | Tailwind Class |
|-------|---------------|
| `#60A5FA` | `bg-blue-400` |
| `#3B82F6` | `bg-blue-500` |
| `#DBEAFE` | `bg-blue-100` |
| `#EFF6FF` | `bg-blue-50` |
| `#F1F5F9` | `bg-slate-100` |
| `#475569` | `text-slate-600` |
| `#94A3B8` | `text-slate-400` |
| `#E2E8F0` | `border-slate-200` |

（小程序不支持 Tailwind，此处仅作色彩对应参考）

---

> **如何使用本文档**：
> - 新增页面时，严格对照本文档中的 Token 值，不引入新颜色/新字号/新间距。
> - 修改现有页面时，如果发现文档规范与实际代码不一致，以本文档为准修改代码。
> - 设计评审时，对照"设计红线"检查。
