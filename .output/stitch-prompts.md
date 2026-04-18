# Stitch 提示词 — AI 超能助手

> 风格：「AI 极简暗色 + 渐变点缀」
> 配色：Primary #06B6D4 / Secondary #8B5CF6 / Background #0F0F14 / Surface #1A1A24 / Text #F9FAFB / Border #374151
> 字体：系统默认（SF Pro Display / SF Pro Text）
> 圆角：卡片 16px / 按钮 12px / 输入框 24px / 标签 8px
> 视口：390×844px（iPhone 14，移动端）

---

## 界面 1：登录页 `/login`

Design a mobile login page for an AI personal assistant app.

**Visual Style**: Dark mode UI with gradient accents — "AI Minimalist Dark + Gradient Accent". Background is near-black (#0F0F14). Cards use dark surface (#1A1A24). Primary color cyan (#06B6D4) for CTAs, secondary purple (#8B5CF6) for decorative gradient elements. Clean minimalist design with generous white space.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Accent #F472B6, Background #0F0F14, Surface #1A1A24, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151

**Layout**: Single centered screen, top-to-bottom structure. Viewport 390×844px.

**Components**:
- Top area (30% height): Centered logo icon (gradient AI robot icon) + app name "AI 超能助手" below, vertically centered
- Middle: Phone input field with "+86" prefix label on the left, placeholder "请输入手机号", dark surface background #252532, 24px rounded corners (pill shape)
- Checkbox with text: "我已阅读并同意《用户协议》和《隐私政策》" in secondary text color
- Bottom: Full-width gradient CTA button "获取验证码" (Primary→Secondary gradient, 12px rounded corners, 52px height), disabled state is gray and unclickable until checkbox is checked
- Below button: Small centered text "登录即表示你同意我们的服务条款"

**Sample Data**: Phone number displayed in input: "138 1234 5678"

---

## 界面 2：验证码页 `/verify`

Design a mobile verification code page for an AI personal assistant app.

**Visual Style**: Dark mode UI matching the login page. Clean centered layout. The 6-digit code input is the visual focus with large individual boxes. Subtle gradient on the header area.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151

**Layout**: Centered single-screen layout. 390×844px.

**Components**:
- Top left: Back arrow icon (white), next to "验证手机号" title centered
- Center: 6 individual digit input boxes arranged horizontally with small gaps, each box is 48×56px with dark surface background #252532 and 12px rounded corners, auto-focus on the first box
- Below input: Helper text "验证码已发送至 +86 138****5678" in secondary text, "点击修改" in cyan as a tappable link
- Debug label (hidden in production): Small badge "MVP 测试码：123456" in amber color
- Bottom: "重新发送" text button with countdown timer "59秒后可重新发送", countdown counts down from 60
- After countdown ends, button changes to "重新发送" in cyan color

**Sample Data**: Enter code "123456", phone shown as "+86 138****5678"

---

## 界面 3：建档流程 Step 1 — 角色选择 `/onboarding`

Design a mobile onboarding page (Step 1 of 3) for role selection in an AI personal assistant app.

**Visual Style**: Dark mode, card-based selection UI. Each role is a large tappable card with icon, title, and short description. Selected card has gradient border. Progress dots at top show 3 steps with current step filled.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981

**Layout**: Full-screen centered. 390×844px.

**Components**:
- Top: Progress indicator — 3 dots horizontally centered with labels "角色" "目标" "偏好", current step dot filled with gradient, past steps solid cyan, future steps outline only
- Page title: "你希望 AI 超能助手帮你做什么？" centered, 22px semibold
- Subtitle: "选择最符合你的身份" in secondary text, 14px
- 4 role cards in 2×2 grid layout, each card is:
  - 165px wide × 120px tall, dark surface background #1A1A24, 16px rounded corners, 1px border
  - Icon (32px, cyan or purple) at top
  - Role title in bold 16px
  - Short description in secondary text 12px
  - Selected state: gradient border (#06B6D4 → #8B5CF6)
- Role cards content:
  1. Icon: ✍️ Title: "内容创作者" Desc: "多平台发布·素材管理"
  2. Icon: 📚 Title: "知识工作者" Desc: "信息整理·知识检索"
  3. Icon: 🎯 Title: "成长焦虑者" Desc: "目标追踪·每日任务"
  4. Icon: 💻 Title: "开发者" Desc: "代码辅助·自动化"
- Bottom: "下一步" gradient CTA button (disabled and gray until a role is selected), full width with 16px horizontal margin, 52px height, 12px rounded corners
- Top left: "跳过" text link in secondary color

**Sample Data**: User taps "内容创作者" card, card gets gradient border, button enables

---

## 界面 4：AI 对话首页 `/home`（核心入口）

Design the main AI chat home page for an AI personal assistant mobile app.

**Visual Style**: Full-screen dark chat interface. AI messages on the left with a gradient circular avatar. User messages on the right with surface background. Today's tasks card pinned below the chat area with a collapse/expand toggle. Bottom input bar with AI input field. Fixed bottom tab bar.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981, Warning #F59E0B

**Layout**: Full-screen chat with input at bottom, tab bar at very bottom. 390×844px.

**Components**:
- Top header (56px): Left side "今天，4 月 12 日" date text, right side settings gear icon ⚙️ in secondary text
- Greeting section: "早上好，小林 👋" in 18px semibold + below it a small progress bar showing "今日 2/3" with "78%" filled in cyan, tappable
- Chat area (scrollable, fills remaining space above input):
  - AI message bubble: Left-aligned, gradient circular avatar "A" with #8B5CF6→#06B6D4 gradient, message text in white, bubble background #1A1A24 with 16px rounded corners (rounded on top-left and top-right, square bottom-left, rounded bottom-right)
  - User message bubble: Right-aligned, white text, bubble background #252532 with rounded corners reversed
  - Markdown rendering supported (bold, lists, code blocks styled)
- "Today's 3 Tasks" card (below chat, collapsible):
  - Card header: "今日三件事" title + collapse chevron icon, right side shows "2/3 完成" in green
  - Card content (expanded by default):
    - Task 1: Green checkmark ✅ + "08:00 发布小红书笔记" + "必做" tag in cyan, strikethrough text (completed)
    - Task 2: Empty checkbox ☐ + "14:00 策划下周内容选题" + "必做" tag in cyan (pending)
    - Task 3: Empty checkbox ☐ + "21:00 复盘今日数据" + "保底" tag in amber (pending)
  - Each task row is 48px height, tappable checkbox
- Quick tool bar (horizontal scroll, above input):
  - 5 circular icon buttons (44px diameter) with labels below:
    - 📅 日历 | ✍️ 写作 | 🌐 翻译 | 📖 稍后读 | ⋯ 更多
- Input bar (fixed above tab bar, 56px height):
  - Dark surface background #252532 pill-shaped input field, placeholder "问 AI 助手...", send button on right (cyan circle with arrow icon)
- Bottom tab bar (56px, safe area aware):
  - 5 tabs: 首页🏠 | 任务📋 | 成长🎯 | 创作✍️ | 我的👤
  - Active tab: cyan text + icon, inactive: secondary gray text
  - Current tab is "首页"

**Sample Data**:
- AI message: "好的，我来根据你的年度目标「30天涨粉1000」安排本周计划。本周关键行动：周一发布内容A，周三策划内容B，周五分析数据。请确认？"
- User message: "帮我安排本周工作计划"

---

## 界面 5：任务中心 `/tasks`

Design the task management center page for an AI personal assistant mobile app.

**Visual Style**: Dark mode, card-based task list with color-coded priority indicators. Tab-based filtering at top. Floating action button for new tasks. Clean, efficient layout.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981, Warning #F59E0B, Error #EF4444

**Layout**: Header with tabs + scrollable list + FAB. 390×844px.

**Components**:
- Top: "任务中心" title (22px semibold, centered) + today date subtitle
- Tab bar (below title): 4 tabs "全部" "日程" "今日" "逾期" in horizontal row
  - Active tab: cyan text + 2px cyan underline
  - "逾期" tab has red badge with number "3" on the right side of the label
- Task card (swipeable):
  - Left colored border strip (4px wide): High=red #EF4444, Medium=#F59E0B, Low=#9CA3AF
  - Card body: Task title (16px semibold), below it time label "今天 14:00" in secondary text, bottom row has source tag ("AI 三件事·必做" small tag in cyan) + points tag ("+10" small tag in amber)
  - Right side: circular checkbox (24px, cyan border, empty or filled with checkmark)
  - Card height: 80px, 16px rounded corners, dark surface background
  - Swipe left reveals: green ✓ Complete button, amber 🔄 Defer button, red 🗑 Delete button
- Empty state: Centered illustration (simple line art of empty inbox), text "暂无任务" in primary text, secondary text "去首页让 AI 帮你安排！" in secondary color, tappable text in cyan
- FAB button: Bottom right, 56px diameter circle, gradient background (Primary→Secondary), white "+" icon, shadow
- Bottom tab bar: 5 tabs (same as home), "任务" tab is active (cyan)

**Sample Data**:
- Task 1: Left red border, "发布小红书笔记", "今天 14:00", source tag "AI 三件事·必做", points "+10", checkbox unchecked
- Task 2: Left amber border, "策划下周内容选题", "明天 10:00", source tag "AI 三件事·可做", points "+8", checkbox unchecked
- Task 3: Left gray border, "复盘今日数据", "今天 21:00", source tag "AI 三件事·保底", points "+5", checkbox checked with strikethrough

---

## 界面 6：成长地图 `/goals`

Design the growth map page (goal tree visualization) for an AI personal assistant mobile app.

**Visual Style**: Dark mode with data visualization focus. Large ring progress chart at top. Collapsible goal tree cards below. Each goal level has a visual indicator of completion. Warm accent colors for progress, cool grays for incomplete items.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Accent #F472B6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981, Warning #F59E0B

**Layout**: Scrollable page with year selector at top, ring chart, goal tree cards, bottom tab bar. 390×844px.

**Components**:
- Top: "成长地图" title (22px semibold, left aligned) + year selector pills "2025 | 2026" on the right
- Year progress ring (centered, 160px diameter):
  - Outer ring: 8px stroke, gradient from Secondary to Primary, showing 42% completion
  - Center: Large text "42%" in 36px bold + below it "年度完成率" in secondary 14px text
- Quarter completion cards (4 cards in horizontal scroll, below ring):
  - Each card: 80px wide × 64px tall, dark surface background, 12px rounded corners
  - Card content: Quarter label "Q1" in bold, completion percentage "85%" in green if >70%, amber if 40-70%, gray if <40%
  - Q1 card: "Q1" "85%" with green text and green top border 2px
  - Q2 card: "Q2" "62%" with amber text and amber top border 2px
  - Q3 card: "Q3" "进行中" with gray text
  - Q4 card: "Q4" "未开始" with lighter gray text
- Goal tree section (scrollable list):
  - Year goal card (expanded by default): "🎯 年目标" label + "30天小红书涨粉1000" title + progress bar below (42% filled cyan) + checkmark if complete
  - Tap to expand/collapse, chevron icon rotates
  - Inside expanded card (indented, 12px left margin):
    - Quarterly sub-goals as smaller cards:
      - "📌 Q2目标：月涨粉300" with mini progress bar
      - Tap to expand monthly goals:
        - "📌 6月第2周·发布3篇笔记" with ✓ checkmark (completed, green)
        - "📌 6月第3周·策划2个选题" with progress bar 60% filled
        - "📌 6月第4周·互动提升20%" pending (gray)
  - Each goal card: dark surface background, 12px rounded corners, 12px internal padding
- "添加新目标" text button: cyan text, centered, below goal list
- Bottom tab bar: 5 tabs, "成长" tab is active

**Sample Data**:
- Year: 2026, annual progress: 42%
- Q2 June Week 2: "发布3篇小红书笔记" — completed with green checkmark
- Goal: "30天小红书涨粉1000", progress bar showing 42% filled

---

## 界面 7：知识库 `/knowledge`

Design the knowledge base page (bookmarks + read-later + search) for an AI personal assistant mobile app.

**Visual Style**: Dark mode with content-card focus. Source icons for each platform (WeChat, Zhihu, Xiaohongshu, browser). AI-powered search bar at top. Tag pills for filtering. Clean list layout with subtle separators.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151

**Layout**: Search bar + tabs + scrollable list + FAB + bottom tab bar. 390×844px.

**Components**:
- Top: Search bar (full width, 48px height, dark elevated surface #252532, 24px rounded pill shape)
  - Left: 🔍 search icon in secondary color
  - Placeholder: "问知识库..." in secondary text color
  - Right: small mic icon in secondary color for voice input
  - When typing: AI processes query and returns conversational results below
- Tab bar: "全部" "稍后阅读" "收藏" "笔记" — horizontal tabs, active tab has cyan underline
- Knowledge card (for each item):
  - Left: Platform icon (16px) for source indication (WeChat icon, Zhihu icon, Xiaohongshu icon, browser icon)
  - Card content: Article title (16px semibold, 2 lines max), below is AI-generated summary (14px secondary text, 2 lines max)
  - Bottom row: Up to 3 tag pills ("#内容创作" "#小红书" etc, 12px, dark background, secondary text) + "2天前" timestamp in tertiary text
  - Card height: ~100px, 16px rounded corners, dark surface background, 16px horizontal margin, 12px vertical margin
  - Swipe left reveals: delete and archive actions
- Empty state: Centered empty illustration (book/folder icon), text "还没有收藏内容" in primary text, secondary text "去首页让 AI 帮你收集吧", cyan tappable text to jump to home
- FAB button: Bottom right, 56px diameter, gradient background, "+" icon, to add new bookmark/link
- Bottom tab bar: 5 tabs, "知识" tab is active

**Sample Data**:
- Card 1: WeChat icon, title "如何写出爆款小红书标题｜运营研究社", summary "总结了100篇爆款标题的规律，包括数字法、疑问法、情绪法...", tags "#内容创作 #小红书 #标题技巧", "2天前"
- Card 2: Zhihu icon, title "AI 写作工具横向测评 2026", summary "对比了ChatGPT、Claude、文心一言等8款AI写作工具的优劣势...", tags "#AI工具 #写作", "5天前"

---

## 界面 8：创作中心 `/create`

Design the content creation center page for an AI personal assistant mobile app.

**Visual Style**: Dark mode with form focus. Gradient-accented AI writing form at top. Quick action tiles in horizontal scroll. Platform selection for publishing with multi-select checkboxes. Clean, tool-like aesthetic.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Accent #F472B6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981

**Layout**: Scrollable page with form at top, quick tools row, publish panel, bottom tab bar. 390×844px.

**Components**:
- Top: "创作中心" title (22px semibold, left aligned)
- AI writing form card (dark surface, 16px rounded corners, 16px all sides margin):
  - "AI 写作助手" label with gradient text
  - Topic input: Multi-line text area, 80px height, dark elevated background #252532, placeholder "输入创作主题，例如：AI工具如何提升内容创作者效率", 12px rounded corners
  - Style selector: 3 pill buttons in a row "爆款" "专业" "轻松" — selected one has cyan background and white text, others have surface background
  - Word count selector: 3 pills "500字" "1000字" "2000字" — same selection style as style
  - "✍️ 生成内容" gradient button (Primary→Secondary), full width, 48px height, 12px rounded
  - Below button (after generation): Generated content area appears:
    - "📌 建议标题" label + 3 title options as tappable chips
    - "📄 正文内容" label + generated text (scrollable, markdown rendered)
    - "🏷️ SEO标签" label + 4 tag pills in amber color
    - Action buttons: "复制" (outline button) + "发布到平台" (gradient button)
- Quick tools row (horizontal scroll, 64px tall):
  - 4 tool tiles, each 72px wide × 64px tall, dark surface background, 12px rounded corners:
    - 🔥 爆款标题
    - ✏️ 续写扩写
    - 📊 SEO优化
    - 🌐 一键翻译
- Publish panel (below quick tools):
  - "📤 发布到平台" section header
  - Platform checkboxes (vertical list, each 48px height):
    - WeChat icon + "微信公众号" + checkbox
    - Zhihu icon + "知乎" + checkbox
    - Xiaohongshu icon + "小红书" + checkbox
    - Weibo icon + "微博" + checkbox
    - X icon + "X (Twitter)" + checkbox
  - When checked: "已选 2 个平台" counter in cyan appears
  - "一键发布" button below (disabled until at least 1 platform selected)
- Bottom tab bar: 5 tabs, "创作" tab is active

**Sample Data**:
- Topic: "AI 工具如何提升内容创作者效率"
- Selected style: "爆款" (selected)
- Generated title options: "AI时代，内容创作者必备的5个提效神器" / "我用AI工具后，写作效率提升了3倍" / "内容创作者的AI神器清单（2026版）"
- SEO tags: "#AI工具 #内容创作 #效率提升 #小红书爆款"

---

## 界面 9：清债模式 `/debt`

Design the debt clearance mode page (overdue tasks management) for an AI personal assistant mobile app.

**Visual Style**: Dark mode with urgency cues. Red gradient alert banner at top. Overdue task cards with debt score badges. AI-powered recommendations in chat-bubble format. Action buttons with clear affordance. Celebratory animation on debt clearance.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Error #EF4444, Warning #F59E0B, Success #10B981

**Layout**: Alert banner + debt stats + task list + AI suggestions + action buttons + bottom tab bar. 390×844px.

**Components**:
- Alert banner (full width, red gradient background #EF4444→#F59E0B, 16px all sides margin, 12px rounded corners):
  - Warning icon ⚠️ on left
  - Text: "你积压了 5 个逾期任务，开始清债吧！" in bold white
  - Tap to expand debt overview section
- Debt overview (collapsed by default, shows when banner tapped):
  - 3 stat cards in a row: "总债务分 128" / "逾期最长 7天" / "清债进度 40%"
  - Each card: dark surface background, centered large number + label below
- AI suggestion bubble (above task list):
  - Left-aligned bubble with gradient avatar (like chat bubbles)
  - Text: "建议：将『发布周报』降级为每日5分钟快速版，拆成5个小任务分摊完成"
- Overdue task card (similar to regular task card but with red urgency):
  - Red left border strip (4px, Error color)
  - Card content: Task title + "逾期 7 天" red badge + "债务分 21" amber badge
  - Swipe left: "降级" green button / "改期" amber button / "放弃" red button
- Action buttons (bottom of list, full width, 16px margin):
  - "全部降级" outline button (green border, green text)
  - "全部改期" outline button (amber border, amber text)
  - "全部放弃" outline button (red border, red text) — has confirmation dialog
- Success state (after clearing debts): Confetti animation or green checkmark animation + "清债成功！债务分 -128，积分已返还" toast message
- Bottom tab bar: 5 tabs, current tab highlighted

**Sample Data**:
- Task: "发布周报", overdue 7 days, debt score 21, source "手动任务"
- AI suggestion: "根据你的时间记录，建议将『发布周报』降级为每日5分钟快速版"

---

## 界面 10：成就中心 `/rewards`

Design the achievements and rewards center page for an AI personal assistant mobile app.

**Visual Style**: Dark mode with gamification focus. Achievement badges in grid layout. Color-coded rarity tiers (common=gray, rare=blue, epic=purple, legendary=gold). Points display with mini trend chart. Leaderboard with avatar+rank.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Accent #F472B6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Common #6B7280, Rare #3B82F6, Epic #8B5CF6, Legendary #F59E0B

**Layout**: Points overview + achievement grid + leaderboard + bottom tab bar. 390×844px.

**Components**:
- Top: "成就中心" title (22px semibold, left aligned)
- Points overview card (full width, dark surface, 16px rounded corners, 16px margin):
  - "当前积分" label in secondary text (14px)
  - "328" large number in 48px bold, cyan color
  - Below: mini 7-day trend line chart (small sparkline, 40px tall, showing points trend)
  - "本周 +85 分" small text next to trend, green if positive
- Achievement section:
  - "🏆 成就墙" section header + "12/20 已解锁" count
  - 2-column grid of achievement badges:
    - Each badge: 80px wide × 100px tall, dark surface background, 12px rounded corners
    - Badge icon: 40px emoji or icon centered
    - Badge name: 12px text below icon, centered
    - Rarity corner badge: small colored triangle in top-right corner (Common=gray / Rare=blue / Epic=purple / Legendary=gold)
    - Locked badges: grayed out icon + "?" text + lock icon overlay
  - Achievements to show:
    1. ✅ "第一步" (Common, unlocked) — icon 🎯
    2. ✅ "小试牛刀" (Common, unlocked) — icon 🔥
    3. ✅ "首发达人" (Common, unlocked) — icon ✍️
    4. 🔒 "一周坚持" (Rare, 5/7 progress) — icon 📅 with progress ring
    5. 🔒 "月度达人" (Epic) — icon 🏅
    6. 🔒 "清债先锋" (Rare) — icon 💰
    7. 🔒 "目标达成" (Epic) — icon 🎯
    8. 🔒 "完美一天" (Common) — icon ⭐
    9. 🔒 "多平台达人" (Rare) — icon 🌍
    10. 🔒 "成长大师" (Legendary) — icon 👑
- Leaderboard section:
  - "📊 本周排行" header with eye icon for privacy toggle
  - List rows (each 56px height):
    - Rank number (1st/2nd/3rd with medal icons 🥇🥈� third)
    - User avatar (32px circle)
    - Username
    - Points in cyan
  - My rank row (highlighted with Surface Elevated background):
    - "#4" rank + avatar + "我" + "328分"
- Bottom tab bar: 5 tabs, "成就" tab is active

**Sample Data**:
- My points: 328
- Achievements: "第一步" ✅ unlocked / "一周坚持" 5/7 progress (unlocked)
- Leaderboard: 🥇 小明 520分 / 🥈 小红 412分 / 🥉 阿华 380分 / 4. 我 328分

---

## 界面 11：复盘中心 `/reviews`

Design the weekly review center page for an AI personal assistant mobile app.

**Visual Style**: Dark mode with data visualization emphasis. Large completion rate as hero metric. Multiple chart types (ring, line, bar). AI-generated review as chat bubble with typewriter effect styling. Color-coded insights (green for wins, amber for issues).

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Accent #F472B6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Success #10B981, Warning #F59E0B, Error #EF4444

**Layout**: Period selector + hero metric + AI review + charts + bottom tab bar. 390×844px.

**Components**:
- Top: "复盘中心" title (22px semibold, left aligned) + period selector tabs "本周 | 上周 | 本月"
- Hero metric card (full width, dark surface, 16px rounded corners, gradient top border):
  - Gradient top border (4px, Primary→Secondary)
  - "本周完成率" label in secondary text
  - "78%" large number in 48px bold cyan
  - "↑12%" trend indicator in green next to the number (or "↓5%" in red)
  - "较上周提升" small text below
- AI review section (chat-bubble style):
  - Gradient avatar (AI icon) on left
  - Bubble: dark surface background #1A1A24, 16px rounded corners, left-aligned
  - Content structure inside bubble:
    - "✨ 本周高光" header in amber:
      - "周一到周三连续完成所有三件事" ✓
      - "单篇小红书获赞超过 200+" ✓
    - "📉 本周低谷" header in red:
      - "周五延期 2 个任务" ⚠
    - "💡 下周建议" header in cyan:
      - "减少必做任务数量，保证完成率" →
      - "关注周日复盘时间" →
- Charts section (scrollable, 2 charts):
  - Completion ring chart (left, 160px):
    - 120px diameter ring, 8px stroke, cyan color for completed 78%, gray for remaining
    - Center: "78%" large text + "完成" label below
    - Below: "完成任务 14/18 个"
  - 7-day trend line chart (right, 200px wide × 120px tall):
    - X-axis: M T W T F S S (Mon-Sun labels)
    - Y-axis: 0-100%
    - Line: cyan color, dots on each day
    - Dots: filled cyan for completed days, hollow for incomplete
    - Today (Wed) highlighted with larger dot
    - Dots: Mon 85%, Tue 100%, Wed 78%, Thu 62%, Fri gray (empty, future), Sat gray (future), Sun gray (future)
- Points change bar chart (full width, 80px tall):
  - 7 bars for each day of the week
  - Positive bars in cyan (gained points)
  - Negative bars in red (lost points from deferrals)
  - Labels below: Mon +30, Tue +25, Wed +18, Thu -4, Fri -2
- Bottom tab bar: 5 tabs, "复盘" tab is active

**Sample Data**:
- Week completion: 78%, up 12% from last week
- Highs: "周一到周三连续完成" ✓ / "小红书获赞200+" ✓
- Lows: "周五延期2个任务" ⚠
- Suggestions: "减少必做任务" / "关注周日复盘"

---

## 界面 12：设置页 `/settings`

Design the settings page for an AI personal assistant mobile app.

**Visual Style**: Dark mode with grouped list sections. Standard iOS-style grouped settings layout. Each group has a section header and list items. Toggle switches for boolean settings. Disclosure indicators for drill-down items. Danger zone for destructive actions.

**Colors**: Primary #06B6D4, Secondary #8B5CF6, Background #0F0F14, Surface #1A1A24, Surface Elevated #252532, Text Primary #F9FAFB, Text Secondary #9CA3AF, Border #374151, Error #EF4444, Success #10B981

**Layout**: Full-page scrollable grouped list, no bottom tab bar (this is a detail page). 390×844px.

**Components**:
- Top: "设置" title (22px semibold, centered) + back arrow on left (if needed)
- Profile section (group 1):
  - Section header: "个人资料"
  - Profile card row (72px height, tappable): Avatar circle (48px, gradient background) + Name "小林" bold + Phone "138****5678" secondary + Chevron right indicator
- Preferences section (group 2):
  - Section header: "偏好设置"
  - AI model selector row: "🤖 AI 模型" label + current selection "Qwen-max（质量优先）" + Chevron right → tappable to expand model picker sheet
  - Notification channel rows:
    - "🔔 站内推送" label + toggle switch (on, cyan)
    - "💬 企业微信" label + toggle switch (on, cyan)
  - Reminder time row: "⏰ 提醒时间" label + "08:00" secondary text + Chevron right
- Account section (group 3):
  - Section header: "账户管理"
  - "📱 手机号" row: shows "138****5678" + "已绑定" green tag + Chevron right
  - "🔐 微信绑定" row: shows "未绑定" gray tag + Chevron right
  - "🔑 API Key 管理" row: label + "配置我的 Key →" cyan text + Chevron right → opens API key config screen
- About section (group 4):
  - Section header: "关于"
  - "📄 用户协议" row: text only + Chevron right
  - "🔒 隐私政策" row: text only + Chevron right
  - "📱 版本信息" row: shows "v0.1.0" right-aligned secondary text
  - "💬 意见反馈" row: text + Chevron right
  - "📤 分享应用" row: text + Chevron right
- Bottom: "退出登录" text button in Error color #EF4444, centered, with confirmation dialog on tap

**Row styling**: Each row 52px height, dark surface background #1A1A24, left padding 16px, right padding 16px, separator line (1px #374151) between rows except last in group. Chevron icons in secondary color.

**Sample Data**:
- Name: 小林
- Phone: 138****5678
- AI Model: Qwen-max（质量优先）
- Version: v0.1.0
