# Feature Inventory: shejipi.com Mock (设计癖)

A comprehensive feature inventory for a mock implementation of shejipi.com, a Chinese design media platform covering product design, architecture, fashion, technology, creative living, and visual design.

---

## Required Features (Must Have)

### 1. Homepage

- **Hero Carousel**: Rotating banner showcasing 5-8 featured/editor-picked articles with large images, titles, and brief descriptions
- **Article Grid**: Responsive grid layout displaying latest articles with thumbnail, title, category tag, author, date, and view count
- **Category Navigation**: Top-level navigation bar with links to all primary categories
- **Trending Sidebar Widget**: Right-side widget showing top 10 popular/trending articles ranked by views or engagement
- **Footer**: Site links, about info, contact, social media links, copyright notice

### 2. Category Listing Pages

Six primary category pages, each with filtered article listings:

| Category | Slug | Description |
|----------|------|-------------|
| 产品设计 | /category/product-design | Product and industrial design |
| 建筑设计 | /category/architecture | Architecture and spatial design |
| 时尚设计 | /category/fashion | Fashion and apparel design |
| 科技 | /category/technology | Technology and digital innovation |
| 创意生活 | /category/creative-living | Creative lifestyle and home |
| 视觉设计 | /category/visual-design | Visual and graphic design |

Each category page includes:
- Category title and description header
- Filtered article grid (same card format as homepage)
- Pagination controls
- Sidebar with trending articles in that category

### 3. Article Detail Pages

- Full article title and subtitle
- Hero/cover image (full-width)
- Article body with rich content (text, inline images, embedded media)
- Article metadata: author name (linked), publish date, category, view count, comment count
- Tag list displayed below the article
- Related articles section (4-6 articles based on category/tags)
- Comment section (see Comment System below)
- Author bio card with avatar, name, and brief description

### 4. Search Functionality

- **Keyword Search**: Search bar in header; searches across article titles, summaries, and body content
- **Category Filter**: Ability to filter search results by category
- **Search Results Page**: Displays matching articles with highlighted search terms, pagination
- **Empty State**: Friendly message when no results are found
- **Search Endpoint**: `GET /search?q={keyword}&category={category}&page={page}`

### 5. Pagination on List Pages

- Page-based navigation on all listing pages (homepage, category pages, search results, tag pages)
- Display 12 articles per page
- Pagination controls: Previous, Next, numbered page links, total page count
- URL-based pagination: `?page=2`, `?page=3`, etc.

### 6. Comment System

- **View Comments**: Display all comments on an article, sorted by newest first
- **Post Comment**: Authenticated users can submit a comment (text content, up to 500 characters)
- **Comment Display**: Shows commenter name, avatar, timestamp, and content
- **Comment Count**: Shown on article cards and detail pages
- **Nested Replies**: Support one level of reply to existing comments
- **Endpoint**: `GET /articles/{id}/comments`, `POST /articles/{id}/comments`

### 7. User Login/Register (Mock Auth)

- **Login Page**: Username/email and password fields, submit button
- **Register Page**: Username, email, password, confirm password fields
- **Mock Authentication**: No real auth backend; accepts predefined credentials or any valid-format input
- **Session State**: Logged-in state persisted in mock session; affects comment posting ability
- **User Menu**: When logged in, show user avatar, username, and dropdown (profile, bookmarks, logout)
- **Predefined Users**: At least 5 mock user accounts available for testing

### 8. Trending/Popular Articles Sidebar Widget

- Displays top 10 articles ranked by view count
- Shows article title, category, and view count
- Updates based on mock view tracking data
- Appears on homepage, category pages, and article detail pages

### 9. Related Articles on Detail Pages

- Section below article body showing 4-6 related articles
- Relation determined by shared tags and/or same category
- Card format: thumbnail, title, date, category
- Links to respective article detail pages

### 10. Tag-Based Browsing

- **Tag Display**: Tags shown on article cards and detail pages
- **Tag Pages**: `/tag/{tag-slug}` showing all articles with that tag
- **Tag Cloud/List**: Accessible page showing all available tags
- **Tag Filtering**: Tags are clickable, leading to filtered article listings

### 11. Author/Designer Profile Pages

- **Profile Page**: `/author/{author-slug}`
- **Profile Info**: Name, avatar, bio, specialization, social links
- **Published Articles**: Grid of all articles by this author
- **Statistics**: Total articles, total views, join date
- **Pagination**: If author has many articles

### 12. Design Competition Listing Page

- **Competition List**: `/competitions` page showing all design competitions
- **Competition Card**: Title, organizer, deadline, status (ongoing/ended/upcoming), cover image
- **Competition Detail**: `/competitions/{id}` with full description, rules, prizes, timeline
- **Status Filter**: Filter by ongoing, upcoming, or ended competitions

---

## Nice to Have Features

### 13. Newsletter Subscription Form

- Email input field with subscribe button
- Appears in footer and/or sidebar
- Mock submission with success confirmation message
- Basic email format validation

### 14. Social Sharing Buttons

- Share to WeChat (QR code popup), Weibo, QQ, Douban
- Copy link button
- Displayed on article detail pages
- Share count display (mock data)

### 15. Image Lightbox/Gallery on Articles

- Click on article images to open full-size lightbox view
- Navigation between multiple images in an article
- Close button and click-outside-to-close behavior
- Image caption display

### 16. Breadcrumb Navigation

- Displayed on category pages: Home > Category Name
- Displayed on article pages: Home > Category > Article Title
- Displayed on tag pages: Home > Tags > Tag Name
- Clickable breadcrumb links for navigation

### 17. "Load More" or Infinite Scroll Option

- Alternative to traditional pagination
- "Load More" button at bottom of article grid
- Appends next page of articles without full page reload
- Loading spinner/indicator during fetch

### 18. Article View Count Tracking

- Increment view count on each article page visit
- Display view count on article cards and detail pages
- Used to calculate trending/popular articles
- Endpoint: `POST /articles/{id}/view`

### 19. Comment Likes

- Thumbs-up/like button on each comment
- Like count displayed
- Authenticated users can like once per comment
- Endpoint: `POST /comments/{id}/like`

### 20. User Bookmarks/Favorites

- Bookmark button on article cards and detail pages
- Bookmarked articles accessible from user profile/menu
- Toggle bookmark on/off
- Endpoint: `POST /articles/{id}/bookmark`, `GET /user/bookmarks`

---

## Environment Support Features (Hidden)

These endpoints are for test environment management and are not part of the user-facing UI.

### `/env/reset`

- **Method**: `POST`
- **Description**: Reset all mutable state (comments, view counts, bookmarks, user sessions) back to initial seed state
- **Response**: `{ "status": "ok", "message": "State reset to initial seed" }`

### `/env/state`

- **Method**: `GET`
- **Description**: Get a full snapshot of current application state
- **Response**: JSON object containing all articles, comments, users, bookmarks, view counts, session info
- **Use Case**: Verify state changes during testing, take before/after snapshots

### `/env/seed`

- **Method**: `POST`
- **Body**: `{ "seed": "string_or_number" }`
- **Description**: Reseed the mock data with a specific seed value for reproducible test scenarios
- **Response**: `{ "status": "ok", "seed": "...", "stats": { "articles": 50, "comments": 100, ... } }`
- **Use Case**: Deterministic test data generation, reproducible test runs

---

## Data Requirements

### Articles

- **Count**: At least 50 articles distributed across all 6 categories
- **Distribution**: Roughly 8-10 articles per category (slight variation allowed)
- **Content Language**: All in Chinese (Simplified, zh-CN)
- **Titles**: Realistic Chinese article titles relevant to design topics
- **Summaries**: 50-150 character Chinese summaries for each article
- **Body Content**: 300-1000 characters of realistic Chinese article text with paragraph breaks
- **Images**: Each article has 1 cover image and 2-5 inline images (placeholder URLs acceptable)
- **Dates**: Realistic publish dates spanning the last 2 years (2024-05 to 2026-05)
- **View Counts**: Ranging from 100 to 50,000 for realistic distribution

### Authors/Designers

- **Count**: At least 10 distinct authors/designers
- **Fields**: Chinese name, avatar URL, bio (50-100 chars in Chinese), specialization area, join date
- **Article Distribution**: Each author has 3-8 articles

### Design Competitions

- **Count**: At least 3 competitions
- **Status Mix**: At least 1 ongoing, 1 upcoming, 1 ended
- **Fields**: Title (Chinese), organizer, description, deadline, prizes, status, cover image, rules
- **Realistic Content**: Based on real-world design competition formats (Red Dot, iF Design, etc. style)

### Comments

- **Count**: At least 100 comments distributed across articles
- **Distribution**: Popular articles have 10-20 comments; some articles have 0-2 comments
- **Fields**: Commenter name, avatar, timestamp, content (Chinese text, 10-200 chars), like count
- **Replies**: Some comments have 1-3 nested replies

### Tags

- **Count**: At least 30 unique tags
- **Language**: Chinese tags relevant to design topics
- **Examples**: 极简主义, 可持续设计, 智能家居, 3D打印, 用户体验, 包装设计, 概念设计, 获奖作品, 工业设计, 交互设计, 材料创新, 仿生设计, 未来科技, 城市规划, 室内设计, 品牌设计, 插画艺术, 摄影, 手工艺, 数字艺术, 环保, 模块化, 无障碍设计, 汽车设计, 灯光设计, 纺织设计, 陶瓷, 木工, 金属工艺, 玻璃艺术
- **Distribution**: Each article has 2-5 tags; popular tags appear on 5-15 articles

### Users (Mock Accounts)

- **Count**: At least 5 predefined user accounts for testing
- **Fields**: Username, email, password (plain text for mock), display name (Chinese), avatar URL
- **Roles**: At least 1 admin-type user, rest are regular users

---

## API Endpoint Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Homepage (rendered or JSON) |
| GET | `/category/{slug}` | Category listing |
| GET | `/article/{id}` | Article detail |
| GET | `/search` | Search results |
| GET | `/tag/{slug}` | Tag-based listing |
| GET | `/author/{slug}` | Author profile |
| GET | `/competitions` | Competition listing |
| GET | `/competitions/{id}` | Competition detail |
| POST | `/auth/login` | User login |
| POST | `/auth/register` | User register |
| POST | `/auth/logout` | User logout |
| GET | `/articles/{id}/comments` | Get comments |
| POST | `/articles/{id}/comments` | Post comment |
| POST | `/articles/{id}/view` | Track view |
| POST | `/articles/{id}/bookmark` | Toggle bookmark |
| GET | `/user/bookmarks` | Get user bookmarks |
| POST | `/comments/{id}/like` | Like a comment |
| POST | `/env/reset` | Reset state |
| GET | `/env/state` | Get state snapshot |
| POST | `/env/seed` | Reseed data |

---

## Technical Notes

- All text content should be in Simplified Chinese (zh-CN)
- Date format: ISO 8601 (e.g., `2025-03-15T10:30:00+08:00`)
- Image URLs can use placeholder services or local static assets
- Mock auth should use simple token-based session (no real security required)
- All list endpoints support `?page={n}&per_page={n}` query parameters
- Response format: Server-rendered HTML pages with optional JSON API mode via `Accept: application/json` header
