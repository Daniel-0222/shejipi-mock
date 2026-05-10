# TARGET_SITE_SPEC.md -- shejipi.com (设计癖)

## 1. Site Overview

**URL:** https://www.shejipi.com  
**Name:** 设计癖 (shejipi -- "Design Pi" / "Design Addiction")  
**Language:** Chinese (Simplified, zh-CN)  
**Type:** Design media platform and community  

shejipi.com is one of China's leading online design media platforms. It covers industrial design, product design, architecture, fashion, technology, and creative lifestyle. The site publishes editorial articles, design competition announcements, designer interviews, and curated product showcases. Its audience includes professional designers, design students, creative industry practitioners, and design enthusiasts.

The brand name "设计癖" literally translates to "design obsession" or "design addiction," reflecting its mission to foster passion for good design.

---

## 2. Main Pages and Sections

### 2.1 Homepage (首页)

| Element | Description |
|---|---|
| Hero Banner / Carousel | Large rotating banner at the top showcasing featured or editor-picked articles. Typically 3-5 slides with full-width images, overlay titles, and brief descriptions. |
| Category Navigation Bar | Horizontal row of category links directly below the header or integrated into the top navigation. |
| Featured Articles Grid | A grid of article cards below the hero area. Each card includes a thumbnail image, title, brief excerpt, author name, publish date, and view/comment counts. |
| Trending / Popular Sidebar | A sidebar widget (on wider viewports) listing the most popular or most-read articles, typically showing title and view count. |
| Latest Articles Feed | A chronological feed of the most recent articles, usually displayed as a vertical list or card grid with pagination. |
| Newsletter Subscription | A call-to-action block inviting visitors to subscribe to the email newsletter. Includes an email input field and subscribe button. |
| Ad Placements | Banner ads or sponsored content blocks interspersed in the layout (mocked as placeholder banners). |

### 2.2 Category Pages (分类页)

The site organizes content into major editorial categories. Each category page displays a filtered list of articles belonging to that category.

**Primary Categories:**

| Chinese Name | English Translation | Slug/Path |
|---|---|---|
| 产品设计 | Product Design | `/category/product-design` |
| 建筑设计 | Architecture & Interior | `/category/architecture` |
| 时尚设计 | Fashion Design | `/category/fashion` |
| 科技 | Technology | `/category/technology` |
| 创意生活 | Creative Living / Lifestyle | `/category/creative-living` |
| 视觉设计 | Visual / Graphic Design | `/category/visual-design` |

**Category Page Layout:**

- Category title and optional description at the top.
- Grid or list of article cards filtered to that category.
- Pagination controls at the bottom (numbered pages, previous/next).
- Sidebar with trending articles and tag cloud.
- Breadcrumb navigation: 首页 > 分类名称.

### 2.3 Article Detail Page (文章详情页)

The article detail page is the core content page of the site.

**Layout and Elements:**

| Element | Description |
|---|---|
| Breadcrumbs | 首页 > 分类 > 文章标题 |
| Article Title | Large heading (h1) displaying the full article title. |
| Meta Information | Author name (with link to author profile), publish date, category tag(s), view count, comment count. |
| Cover Image | A large hero/cover image at the top of the article body. |
| Article Body | Rich HTML content including paragraphs, subheadings, inline images, image galleries, blockquotes, and embedded media. Articles are typically 500-2000 words with 3-10 images. |
| Image Gallery | Some articles contain image galleries or slideshows showcasing multiple product images or design renderings. |
| Tags | A list of tags/keywords at the end of the article body (e.g., #工业设计 #概念产品 #红点奖). |
| Social Sharing | Share buttons for WeChat, Weibo, QQ, and generic copy-link. |
| Author Box | A brief author bio card with avatar, name, description, and link to their profile page. |
| Related Articles | A grid or list of 4-6 related articles based on category and tags, displayed below the article body. |
| Comment Section | User comments displayed chronologically. Each comment shows user avatar, username, timestamp, comment text, and a like button. A text area and submit button allow logged-in users to post new comments. |

### 2.4 Search Page (搜索页)

**Path:** `/search?q=关键词`

| Element | Description |
|---|---|
| Search Input | A prominent search bar pre-filled with the current query, with a search/submit button. |
| Result Count | Text indicating total number of results (e.g., "找到 42 篇关于 '智能家居' 的文章"). |
| Filter / Sort Options | Filter by category (dropdown or checkbox list). Sort by relevance, date (newest first), or popularity. |
| Results List | Article cards displayed in a list format with thumbnail, title, excerpt (with keyword highlighting), author, date, and category tag. |
| Pagination | Numbered pagination at the bottom. |
| No Results State | Friendly message when no results are found, with suggestions to try different keywords. |

### 2.5 Designer / Author Profile Page (设计师/作者页)

**Path:** `/author/{username}`

| Element | Description |
|---|---|
| Profile Header | Author avatar (large), display name, title/role, short bio. |
| Social Links | Links to the author's external profiles (Weibo, Behance, personal site, etc.). |
| Published Articles | A paginated grid/list of all articles written by this author, sorted by date descending. |
| Stats | Total articles published, total views received. |

### 2.6 Design Competition Pages (设计大赛)

**Path:** `/competition` or `/dasai`

| Element | Description |
|---|---|
| Competition Listing | A page listing active and past design competitions with banner images, titles, deadlines, and status (open/closed/judging). |
| Competition Detail | Individual competition page with full description, rules, timeline, prizes, judges panel, submission guidelines, and sponsor logos. |
| Past Winners | Gallery of winning entries from previous competitions. |

### 2.7 About Page (关于我们)

**Path:** `/about`

| Element | Description |
|---|---|
| Brand Story | Description of shejipi's mission, history, and editorial philosophy. |
| Team | Optionally lists key editorial team members. |
| Contact Information | Email, social media links, business inquiries contact. |
| Media Kit / Advertising | Link or brief info about advertising and partnership opportunities. |

---

## 3. Key Features

### 3.1 Article Browsing

- Browse articles by category, tag, or chronological listing.
- Each article card shows: thumbnail, title, excerpt (1-2 lines), author, date, view count, comment count.
- Card hover effect: subtle shadow lift or image zoom.

### 3.2 Search

- Full-text keyword search across article titles and content.
- Category filter to narrow results.
- Sort options: relevance, newest, most popular.
- Keyword highlighting in search result excerpts.

### 3.3 Image Galleries

- Articles may contain inline image galleries.
- Clicking an image opens a lightbox/modal for full-size viewing.
- Lightbox supports previous/next navigation and close button.

### 3.4 Comment System

- Logged-in users can post comments on articles.
- Comments display in chronological order.
- Each comment shows: user avatar, username, timestamp, text, like count.
- Users can like/upvote comments.
- Comment form includes a text area and submit button.
- Non-logged-in users see a prompt to log in before commenting.

### 3.5 User Registration and Login (Mock)

- Registration form: username, email, password, confirm password.
- Login form: email/username and password.
- Mock authentication (no real backend; stores state in localStorage or session).
- Logged-in state shows user avatar and username in header, with dropdown for profile and logout.

### 3.6 Pagination

- Category pages and search results use numbered pagination.
- Format: Previous | 1 | 2 | 3 | ... | 10 | Next.
- Current page is visually highlighted.
- Typically 10-12 articles per page.

### 3.7 Trending / Popular Articles

- Sidebar widget showing top 5-10 most-viewed or most-commented articles.
- Displayed as a numbered list with article title and view count.
- May also appear as a horizontal scrolling section on mobile.

### 3.8 Related Articles

- Displayed at the bottom of article detail pages.
- 4-6 articles selected based on shared category and/or tags.
- Shown as a card grid with thumbnails and titles.

### 3.9 Social Sharing

- Share buttons on article detail pages.
- Platforms: WeChat (微信), Weibo (微博), QQ, copy link.
- WeChat sharing may display a QR code overlay.

### 3.10 Newsletter Subscription

- Email input field with subscribe button.
- Appears on the homepage and optionally in the footer or article pages.
- Confirmation message on successful subscription (mock).

---

## 4. Visual Design

### 4.1 Overall Aesthetic

- Clean, modern, magazine-style layout.
- Generous white space with clear content hierarchy.
- Professional editorial feel appropriate for a design media publication.
- High-quality imagery is central to the visual experience.

### 4.2 Color Scheme

| Role | Color | Notes |
|---|---|---|
| Primary Accent | Red (#C62828 or similar deep red) | Used for the logo, active nav links, buttons, and key interactive elements. Evokes a bold, design-forward identity. |
| Secondary Accent | Dark gray / charcoal (#333333) | Used for headings, body text, and secondary UI elements. |
| Background | White (#FFFFFF) | Primary page background. |
| Card Background | Light gray (#F5F5F5 or #FAFAFA) | Subtle background for card components and sidebar areas. |
| Text Primary | Near-black (#222222) | Article body text and headings. |
| Text Secondary | Medium gray (#888888 or #999999) | Meta information, dates, view counts, secondary labels. |
| Link Color | Primary red or dark blue | Inline text links within article bodies. |
| Border / Divider | Light gray (#E0E0E0) | Thin lines separating sections and cards. |

### 4.3 Typography

- **Headings:** Bold sans-serif font. System fonts or web fonts such as "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif.
- **Body Text:** Regular weight sans-serif, 16px base size, 1.7-1.8 line height for comfortable Chinese text reading.
- **English Text:** Optionally use a complementary Latin font (e.g., "Helvetica Neue", Arial).
- **Article Titles:** Large (24-32px on desktop), bold weight.
- **Card Titles:** Medium (16-18px), semi-bold or bold.

### 4.4 Layout

- **Max Content Width:** 1200px, centered.
- **Grid System:** Responsive grid, typically 3-4 columns for article cards on desktop, 2 columns on tablet, 1 column on mobile.
- **Sidebar:** Right sidebar on desktop (approximately 300px wide) for trending articles, tag cloud, ads. Collapses below main content on smaller screens.
- **Article Body:** Single-column centered layout, max-width 720-800px for optimal readability.

### 4.5 Card Design

- Rectangular cards with a thumbnail image (16:9 or 4:3 aspect ratio) at the top.
- Title below the image, 1-2 lines with text-overflow ellipsis.
- Excerpt text (optional), 2 lines max.
- Meta row at the bottom: author, date, view/comment icons with counts.
- Subtle border or shadow. Hover state with slight elevation/shadow increase.
- Border radius: 4-8px.

### 4.6 Responsive Design

| Breakpoint | Layout |
|---|---|
| Desktop (>= 1024px) | Full layout with sidebar, 3-4 column article grid, horizontal nav. |
| Tablet (768px - 1023px) | 2-column article grid, sidebar below main content, nav may collapse into hamburger. |
| Mobile (< 768px) | Single-column layout, hamburger menu, stacked content, full-width cards. |

---

## 5. Navigation

### 5.1 Top Navigation Bar (顶部导航栏)

| Element | Description |
|---|---|
| Logo | shejipi / 设计癖 logo on the left side. Links to homepage. |
| Category Links | Horizontal links to main categories: 产品设计, 建筑设计, 时尚设计, 科技, 创意生活, 视觉设计. |
| Search Icon / Bar | A search icon that expands into an input field, or a persistent compact search bar on the right side of the nav. |
| User Area | Login/Register links when logged out. User avatar with dropdown (profile, logout) when logged in. |

- **Sticky header:** The navigation bar stays fixed at the top on scroll.
- **Mobile:** Collapses into a hamburger menu icon that opens a slide-out or dropdown menu.

### 5.2 Footer (页脚)

| Element | Description |
|---|---|
| Logo / Brand | Small version of the logo or site name. |
| Quick Links | Links to: 关于我们 (About), 联系我们 (Contact), 广告合作 (Advertising), 投稿 (Submit Article), 隐私政策 (Privacy Policy). |
| Social Media Links | Icons linking to official WeChat, Weibo, and other social profiles. |
| Newsletter CTA | Optional email subscription form. |
| Copyright | Copyright text, e.g., "Copyright 2015-2026 shejipi.com 设计癖 版权所有". |
| ICP备案号 | China ICP registration number (mocked, e.g., "京ICP备XXXXXXXX号"). |

### 5.3 Breadcrumbs (面包屑导航)

- Displayed on category pages and article detail pages.
- Format: 首页 > 分类名 > 文章标题 (on article pages) or 首页 > 分类名 (on category pages).
- Positioned below the top nav bar, above the main content area.

---

## 6. Data Model (Mock Data Structure)

### 6.1 Article

```json
{
  "id": 1,
  "title": "小米发布全新智能家居设计系列",
  "slug": "xiaomi-smart-home-design-series",
  "excerpt": "小米最新发布的智能家居系列以极简主义设计语言重新定义了...",
  "content": "<p>Full HTML content...</p>",
  "coverImage": "/images/articles/xiaomi-smart-home.jpg",
  "images": [
    "/images/articles/xiaomi-smart-home-1.jpg",
    "/images/articles/xiaomi-smart-home-2.jpg"
  ],
  "category": "product-design",
  "categoryName": "产品设计",
  "tags": ["智能家居", "小米", "工业设计", "极简主义"],
  "author": {
    "id": 1,
    "name": "李明",
    "avatar": "/images/authors/liming.jpg",
    "bio": "资深设计编辑，关注工业设计与科技产品。"
  },
  "publishDate": "2026-05-08",
  "viewCount": 3420,
  "commentCount": 18,
  "isEditor Pick": true
}
```

### 6.2 Comment

```json
{
  "id": 1,
  "articleId": 1,
  "user": {
    "id": 10,
    "name": "设计爱好者",
    "avatar": "/images/users/default.jpg"
  },
  "content": "这个设计真的很棒，特别喜欢那个台灯的造型！",
  "timestamp": "2026-05-09T14:30:00Z",
  "likeCount": 5
}
```

### 6.3 User

```json
{
  "id": 10,
  "username": "designfan",
  "displayName": "设计爱好者",
  "email": "fan@example.com",
  "avatar": "/images/users/default.jpg",
  "bio": "热爱设计和创意生活。",
  "joinDate": "2025-03-15"
}
```

### 6.4 Competition

```json
{
  "id": 1,
  "title": "2026设计癖年度设计大赛",
  "slug": "2026-shejipi-annual-design-competition",
  "description": "面向全国青年设计师的年度设计竞赛...",
  "bannerImage": "/images/competitions/2026-annual.jpg",
  "deadline": "2026-08-31",
  "status": "open",
  "prizes": ["一等奖: ¥50,000", "二等奖: ¥20,000", "三等奖: ¥10,000"],
  "judges": ["张三", "李四", "王五"]
}
```

---

## 7. URL Structure

| Page | URL Pattern | Example |
|---|---|---|
| Homepage | `/` | `/` |
| Category | `/category/{slug}` | `/category/product-design` |
| Article Detail | `/article/{id}` or `/article/{slug}` | `/article/xiaomi-smart-home-design-series` |
| Search | `/search?q={keyword}` | `/search?q=智能家居` |
| Author Profile | `/author/{username}` | `/author/liming` |
| Competitions | `/competition` | `/competition` |
| Competition Detail | `/competition/{slug}` | `/competition/2026-shejipi-annual` |
| About | `/about` | `/about` |
| Login | `/login` | `/login` |
| Register | `/register` | `/register` |

---

## 8. Interaction Specifications

### 8.1 Hero Carousel

- Auto-advances every 5 seconds.
- Manual navigation via left/right arrows and dot indicators.
- Clicking a slide navigates to the corresponding article.
- Pauses auto-advance on hover.

### 8.2 Article Card Click

- Entire card is clickable and navigates to the article detail page.
- Cursor changes to pointer on hover.

### 8.3 Comment Posting

- User types comment text in the text area.
- Clicks "发表评论" (Post Comment) button.
- Comment appears at the bottom of the comment list (or top, depending on sort order).
- Empty submission shows validation error: "请输入评论内容" (Please enter comment content).
- Non-logged-in users see: "请先登录后再评论" (Please log in before commenting) with a login link.

### 8.4 Search

- User types a query into the search bar and presses Enter or clicks the search icon.
- Page navigates to `/search?q={query}`.
- Results load with a brief loading indicator.

### 8.5 Pagination

- Clicking a page number loads that page of results.
- Previous/Next buttons are disabled when on the first/last page respectively.
- Scrolls to top of the article list on page change.

### 8.6 Image Lightbox

- Clicking an image in an article opens a full-screen or centered modal overlay.
- The overlay shows the image at full resolution with a dark backdrop.
- Previous/Next arrows navigate between images in the article.
- Close button (X) or clicking the backdrop dismisses the lightbox.
- Keyboard: Escape to close, left/right arrows to navigate.

### 8.7 Login / Register (Mock)

- Login form validates that both fields are filled.
- On mock "success," stores a user object in localStorage and redirects to the homepage.
- Register form validates matching passwords and non-empty fields.
- Error states shown inline below form fields.

### 8.8 Social Sharing

- Clicking a share button opens the respective platform's share dialog in a new window/tab.
- WeChat share shows a QR code modal (mock).
- Copy link button copies the article URL to the clipboard with a brief "已复制" (Copied) tooltip.

### 8.9 Newsletter Subscription

- User enters email and clicks "订阅" (Subscribe).
- Basic email format validation.
- On success: displays "订阅成功！感谢您的关注。" (Subscription successful! Thank you for your attention.)
- On invalid email: displays "请输入有效的邮箱地址" (Please enter a valid email address).

---

## 9. Content Guidelines for Mock Data

- Use realistic Chinese article titles and excerpts about design topics.
- Cover a range of categories to demonstrate the full taxonomy.
- Include a mix of articles with different view counts and comment counts to demonstrate popularity sorting.
- Use placeholder images with appropriate aspect ratios (16:9 for covers, various for inline images).
- Author names should be realistic Chinese names.
- Tag values should reflect real design terminology in Chinese.
- Include at least 30-50 articles across categories to populate pagination properly.
- Include at least 1-2 mock design competitions.
- Some articles should have 5-10 comments to demonstrate the comment system.

---

## 10. Accessibility and Performance Notes

- All images should have descriptive `alt` text in Chinese.
- Semantic HTML: use `<article>`, `<nav>`, `<header>`, `<footer>`, `<main>`, `<aside>` elements appropriately.
- Ensure sufficient color contrast for text on all backgrounds.
- Keyboard navigable interactive elements (links, buttons, form inputs).
- Lazy-load images below the fold for performance.
- Minified CSS/JS in production build.
