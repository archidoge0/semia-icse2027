---
name: pancake-skills
description: Tương tác với Pancake Platform API để quản lý pages, conversations, messages, customers, statistics, tags, posts, users. Sử dụng khi cần (1) Quản lý pages và tạo access token, (2) Xử lý conversations và messages, (3) Quản lý thông tin customers, (4) Xem statistics và analytics, (5) Quản lý tags và posts, (6) Quản lý users/staff, (7) Upload media content, (8) Chat plugin operations.
---

# pancake-skills

## Mục tiêu

Skill này cung cấp khả năng tương tác với Pancake Platform API - nền tảng quản lý bán hàng đa kênh. Hỗ trợ đầy đủ các thao tác:

- **Pages**: Liệt kê pages, tạo page access token
- **Conversations**: Quản lý hội thoại, gán tags, assign staff, đánh dấu read/unread
- **Messages**: Lấy lịch sử tin nhắn, gửi tin nhắn (inbox, reply comment, private reply)
- **Customers**: Quản lý khách hàng, thêm/sửa/xóa notes
- **Statistics**: Thống kê ads, engagement, page, tags, users
- **Tags**: Liệt kê tags của page
- **Posts**: Liệt kê bài viết
- **Users**: Quản lý staff, cấu hình round robin
- **Upload**: Upload media content
- **Chat Plugin**: Gửi tin nhắn qua chat plugin

## Thiết lập môi trường (bắt buộc)

**User API** (endpoints `/api/v1/pages`):
- `USER_ACCESS_TOKEN`: Token cá nhân, lấy từ **Account → Personal Settings**. Có hiệu lực 90 ngày.

**Page API** (endpoints `/api/public_api/v1` và `/api/public_api/v2`):
- `PAGE_ACCESS_TOKEN`: Token của page, lấy từ **Settings → Tools**. Không hết hạn trừ khi xóa/renew.

**Tuỳ chọn**:
- `PANCAKE_BASE_URL`: Mặc định `https://pages.fm`
- `CONFIRM_WRITE`: Set `YES` để cho phép thao tác ghi (POST/PUT/DELETE)

## Cách gọi nhanh

Script gợi ý: `scripts/pancake.sh`

### Ví dụ GET

```bash
# Liệt kê pages (User API)
export USER_ACCESS_TOKEN="***"
bash scripts/pancake.sh pages-list

# Liệt kê conversations của page (Page API)
export PAGE_ACCESS_TOKEN="***"
bash scripts/pancake.sh conversations-list 123456789

# Lọc conversations theo tags và type
bash scripts/pancake.sh conversations-list 123456789 "?tags=1,2&type=INBOX"

# Lấy tin nhắn trong conversation
bash scripts/pancake.sh messages-list 123456789 conv_abc123

# Liệt kê tags
bash scripts/pancake.sh tags-list 123456789

# Liệt kê staff
bash scripts/pancake.sh users-list 123456789

# Thống kê page (SINCE/UNTIL là Unix timestamp)
bash scripts/pancake.sh stats-page 123456789 1704067200 1706745600
```

### Ví dụ WRITE

```bash
export PAGE_ACCESS_TOKEN="***"
export CONFIRM_WRITE=YES

# Gửi tin nhắn inbox
echo '{"action":"reply_inbox","message":"Xin chào!"}' | \
  bash scripts/pancake.sh messages-send 123456789 conv_abc123

# Gửi tin nhắn với attachment (dùng content_ids từ upload API)
echo '{"action":"reply_inbox","content_ids":["xxx"]}' | \
  bash scripts/pancake.sh messages-send 123456789 conv_abc123

# Reply comment
echo '{"action":"reply_comment","message_id":"comment123","message":"Cảm ơn bạn!"}' | \
  bash scripts/pancake.sh messages-send 123456789 conv_abc123

# Private reply từ comment
echo '{"action":"private_replies","post_id":"post123","message_id":"comment123","message":"Inbox nhé!"}' | \
  bash scripts/pancake.sh messages-send 123456789 conv_abc123

# Thêm tag vào conversation
echo '{"action":"add","tag_id":"123"}' | \
  bash scripts/pancake.sh conversations-tag 123456789 conv_abc123

# Gỡ tag khỏi conversation
echo '{"action":"remove","tag_id":"123"}' | \
  bash scripts/pancake.sh conversations-tag 123456789 conv_abc123

# Assign staff vào conversation
echo '{"assignee_ids":["user-uuid-1","user-uuid-2"]}' | \
  bash scripts/pancake.sh conversations-assign 123456789 conv_abc123

# Đánh dấu conversation đã đọc
bash scripts/pancake.sh conversations-read 123456789 conv_abc123

# Cập nhật thông tin khách hàng
echo '{"changes":{"name":"Nguyễn Văn A","gender":"male","birthday":"1990-01-15"}}' | \
  bash scripts/pancake.sh customers-update 123456789 customer_uuid

# Thêm ghi chú cho khách hàng
echo '{"message":"Khách hàng VIP, ưu tiên hỗ trợ"}' | \
  bash scripts/pancake.sh customers-add-note 123456789 customer_uuid

# Upload file
bash scripts/pancake.sh upload 123456789 /path/to/image.jpg

# Cập nhật round robin users
echo '{"inbox":["user-uuid-1"],"comment":["user-uuid-2"]}' | \
  bash scripts/pancake.sh users-round-robin 123456789
```

## Guardrails

- Không ghi dữ liệu khi chưa set `CONFIRM_WRITE=YES`
- Với thao tác ghi: luôn chạy 1 lệnh GET trước để xác nhận ID/shape dữ liệu
- Không lưu access token vào repo
- **QUAN TRỌNG**: Khi gửi message, `message` và `content_ids` là **MUTUALLY EXCLUSIVE** - không được gửi cả hai cùng lúc

## Endpoint thuộc skill này

### User API (`https://pages.fm/api/v1`)
- `GET /pages` - Liệt kê pages
- `POST /pages/{page_id}/generate_page_access_token` - Tạo page access token

### Page API v2 (`https://pages.fm/api/public_api/v2`)
- `GET /pages/{page_id}/conversations` - Liệt kê conversations

### Page API v1 (`https://pages.fm/api/public_api/v1`)

**Conversations:**
- `POST /pages/{page_id}/conversations/{conversation_id}/tags` - Thêm/xóa tag
- `POST /pages/{page_id}/conversations/{conversation_id}/assign` - Assign staff
- `POST /pages/{page_id}/conversations/{conversation_id}/read` - Đánh dấu đã đọc
- `POST /pages/{page_id}/conversations/{conversation_id}/unread` - Đánh dấu chưa đọc

**Messages:**
- `GET /pages/{page_id}/conversations/{conversation_id}/messages` - Lấy tin nhắn
- `POST /pages/{page_id}/conversations/{conversation_id}/messages` - Gửi tin nhắn

**Customers:**
- `GET /pages/{page_id}/page_customers` - Liệt kê khách hàng
- `PUT /pages/{page_id}/page_customers/{page_customer_id}` - Cập nhật khách hàng
- `POST /pages/{page_id}/page_customers/{page_customer_id}/notes` - Thêm ghi chú
- `PUT /pages/{page_id}/page_customers/{page_customer_id}/notes` - Sửa ghi chú
- `DELETE /pages/{page_id}/page_customers/{page_customer_id}/notes` - Xóa ghi chú

**Statistics:**
- `GET /pages/{page_id}/statistics/pages_campaigns` - Thống kê chiến dịch quảng cáo
- `GET /pages/{page_id}/statistics/ads` - Thống kê quảng cáo
- `GET /pages/{page_id}/statistics/customer_engagements` - Thống kê tương tác
- `GET /pages/{page_id}/statistics/pages` - Thống kê page
- `GET /pages/{page_id}/statistics/tags` - Thống kê tags
- `GET /pages/{page_id}/statistics/users` - Thống kê users

**Other:**
- `GET /pages/{page_id}/tags` - Liệt kê tags
- `GET /pages/{page_id}/posts` - Liệt kê bài viết
- `GET /pages/{page_id}/users` - Liệt kê users
- `POST /pages/{page_id}/round_robin_users` - Cập nhật round robin
- `GET /pages/{page_id}/sip_call_logs` - Lấy lịch sử cuộc gọi
- `GET /pages/{page_id}/export_data` - Export dữ liệu
- `POST /pages/{page_id}/upload_contents` - Upload media

### Chat Plugin (`https://pages.fm/api/v1`)
- `POST /pke_chat_plugin/messages` - Gửi tin nhắn qua chat plugin
- `GET /pke_chat_plugin/messages` - Lấy tin nhắn chat plugin

## Tham chiếu

- OpenAPI spec: `references/openapi-pancake.yaml`
- Xem chi tiết parameters và response schema trong file OpenAPI

## [Additional Markdown]

### README.md

# pancake-skills

Claude Code skill for interacting with the Pancake Platform API - a multi-channel sales management platform.

## Installation

Copy the skill directory to your Claude skills folder:
```bash
cp -r pancake-skills ~/.claude/skills/
```

## Environment Variables

### Required

| Variable | Description | How to obtain |
|----------|-------------|---------------|
| `USER_ACCESS_TOKEN` | Personal access token (90-day validity) | Account → Personal Settings |
| `PAGE_ACCESS_TOKEN` | Page access token (no expiration) | Page Settings → Tools |

### Optional

| Variable | Default | Description |
|----------|---------|-------------|
| `PANCAKE_BASE_URL` | `https://pages.fm` | Override API base URL |
| `CONFIRM_WRITE` | - | Set to `YES` to allow write operations |

## Quick Start

### List your pages

```bash
export USER_ACCESS_TOKEN="your_token"
bash scripts/pancake.sh pages-list
```

### List conversations

```bash
export PAGE_ACCESS_TOKEN="your_page_token"
bash scripts/pancake.sh conversations-list 123456789
```

### Send a message

```bash
export PAGE_ACCESS_TOKEN="your_page_token"
export CONFIRM_WRITE=YES

echo '{"action":"reply_inbox","message":"Hello!"}' | \
  bash scripts/pancake.sh messages-send 123456789 conversation_id
```

## Available Commands

### Pages
| Command | Description |
|---------|-------------|
| `pages-list` | List all pages |
| `pages-generate-token PAGE_ID` | Generate page access token |

### Conversations
| Command | Description |
|---------|-------------|
| `conversations-list PAGE_ID [QUERY]` | List conversations |
| `conversations-tag PAGE_ID CONV_ID` | Add/remove tag (stdin: JSON) |
| `conversations-assign PAGE_ID CONV_ID` | Assign staff (stdin: JSON) |
| `conversations-read PAGE_ID CONV_ID` | Mark as read |
| `conversations-unread PAGE_ID CONV_ID` | Mark as unread |

### Messages
| Command | Description |
|---------|-------------|
| `messages-list PAGE_ID CONV_ID [COUNT]` | Get messages |
| `messages-send PAGE_ID CONV_ID` | Send message (stdin: JSON) |

### Customers
| Command | Description |
|---------|-------------|
| `customers-list PAGE_ID SINCE UNTIL PAGE [SIZE] [ORDER]` | List customers |
| `customers-update PAGE_ID CUST_ID` | Update customer (stdin: JSON) |
| `customers-add-note PAGE_ID CUST_ID` | Add note (stdin: JSON) |
| `customers-update-note PAGE_ID CUST_ID` | Update note (stdin: JSON) |
| `customers-delete-note PAGE_ID CUST_ID` | Delete note (stdin: JSON) |

### Statistics
| Command | Description |
|---------|-------------|
| `stats-campaigns PAGE_ID SINCE UNTIL` | Ads campaign stats |
| `stats-ads PAGE_ID SINCE UNTIL TYPE` | Ads stats (by_id/by_time) |
| `stats-engagement PAGE_ID DATE_RANGE [BY_HOUR]` | Engagement stats |
| `stats-page PAGE_ID SINCE UNTIL` | Page stats |
| `stats-tags PAGE_ID SINCE UNTIL` | Tag stats |
| `stats-users PAGE_ID DATE_RANGE` | User stats |
| `stats-new-customers PAGE_ID DATE_RANGE [GROUP]` | New customer stats |

### Tags, Posts, Users
| Command | Description |
|---------|-------------|
| `tags-list PAGE_ID` | List all tags |
| `posts-list PAGE_ID SINCE UNTIL PAGE SIZE [TYPE]` | List posts |
| `users-list PAGE_ID` | List staff |
| `users-round-robin PAGE_ID` | Update round robin (stdin: JSON) |

### Other
| Command | Description |
|---------|-------------|
| `call-logs PAGE_ID SIP_ID PAGE SIZE [SINCE] [UNTIL]` | Get call logs |
| `export-ads-conversations PAGE_ID SINCE UNTIL [OFFSET]` | Export ads conversations |
| `upload PAGE_ID FILE_PATH` | Upload media |
| `chat-plugin-send PAGE_ID` | Send chat plugin message (stdin: JSON) |
| `chat-plugin-messages PAGE_ID CONV_ID [OFFSET]` | Get chat plugin messages |

## Message Types

### Inbox Message
```json
{
  "action": "reply_inbox",
  "message": "Your text message"
}
```

### Inbox with Attachment
```json
{
  "action": "reply_inbox",
  "content_ids": ["content_id_from_upload"]
}
```

> **Important**: `message` and `content_ids` are mutually exclusive. Do not send both.

### Reply to Comment
```json
{
  "action": "reply_comment",
  "message_id": "comment_id",
  "message": "Your reply"
}
```

### Private Reply
```json
{
  "action": "private_replies",
  "post_id": "post_id",
  "message_id": "comment_id",
  "message": "Your private message"
}
```

## Safety Features

- **Write Protection**: All write operations require `CONFIRM_WRITE=YES`
- **Token Security**: Tokens are URL-encoded automatically
- **Validation**: Clear error messages for missing required parameters

## API Reference

Full OpenAPI specification is available at `references/openapi-pancake.yaml`.

## License

MIT

---

# Tiếng Việt

## Giới thiệu

Claude Code skill để tương tác với Pancake Platform API - nền tảng quản lý bán hàng đa kênh.

## Cài đặt

Copy thư mục skill vào folder skills của Claude:
```bash
cp -r pancake-skills ~/.claude/skills/
```

## Biến môi trường

### Bắt buộc

| Biến | Mô tả | Cách lấy |
|------|-------|----------|
| `USER_ACCESS_TOKEN` | Token cá nhân (hiệu lực 90 ngày) | Account → Personal Settings |
| `PAGE_ACCESS_TOKEN` | Token của page (không hết hạn) | Page Settings → Tools |

### Tuỳ chọn

| Biến | Mặc định | Mô tả |
|------|----------|-------|
| `PANCAKE_BASE_URL` | `https://pages.fm` | Ghi đè URL API |
| `CONFIRM_WRITE` | - | Đặt `YES` để cho phép thao tác ghi |

## Bắt đầu nhanh

### Liệt kê pages

```bash
export USER_ACCESS_TOKEN="token_của_bạn"
bash scripts/pancake.sh pages-list
```

### Liệt kê conversations

```bash
export PAGE_ACCESS_TOKEN="token_page_của_bạn"
bash scripts/pancake.sh conversations-list 123456789
```

### Gửi tin nhắn

```bash
export PAGE_ACCESS_TOKEN="token_page_của_bạn"
export CONFIRM_WRITE=YES

echo '{"action":"reply_inbox","message":"Xin chào!"}' | \
  bash scripts/pancake.sh messages-send 123456789 conversation_id
```

## Các lệnh có sẵn

### Pages
| Lệnh | Mô tả |
|------|-------|
| `pages-list` | Liệt kê tất cả pages |
| `pages-generate-token PAGE_ID` | Tạo page access token |

### Conversations
| Lệnh | Mô tả |
|------|-------|
| `conversations-list PAGE_ID [QUERY]` | Liệt kê conversations |
| `conversations-tag PAGE_ID CONV_ID` | Thêm/xóa tag (stdin: JSON) |
| `conversations-assign PAGE_ID CONV_ID` | Gán nhân viên (stdin: JSON) |
| `conversations-read PAGE_ID CONV_ID` | Đánh dấu đã đọc |
| `conversations-unread PAGE_ID CONV_ID` | Đánh dấu chưa đọc |

### Messages
| Lệnh | Mô tả |
|------|-------|
| `messages-list PAGE_ID CONV_ID [COUNT]` | Lấy tin nhắn |
| `messages-send PAGE_ID CONV_ID` | Gửi tin nhắn (stdin: JSON) |

### Customers
| Lệnh | Mô tả |
|------|-------|
| `customers-list PAGE_ID SINCE UNTIL PAGE [SIZE] [ORDER]` | Liệt kê khách hàng |
| `customers-update PAGE_ID CUST_ID` | Cập nhật khách hàng (stdin: JSON) |
| `customers-add-note PAGE_ID CUST_ID` | Thêm ghi chú (stdin: JSON) |
| `customers-update-note PAGE_ID CUST_ID` | Sửa ghi chú (stdin: JSON) |
| `customers-delete-note PAGE_ID CUST_ID` | Xóa ghi chú (stdin: JSON) |

### Statistics
| Lệnh | Mô tả |
|------|-------|
| `stats-campaigns PAGE_ID SINCE UNTIL` | Thống kê chiến dịch quảng cáo |
| `stats-ads PAGE_ID SINCE UNTIL TYPE` | Thống kê quảng cáo (by_id/by_time) |
| `stats-engagement PAGE_ID DATE_RANGE [BY_HOUR]` | Thống kê tương tác |
| `stats-page PAGE_ID SINCE UNTIL` | Thống kê page |
| `stats-tags PAGE_ID SINCE UNTIL` | Thống kê tags |
| `stats-users PAGE_ID DATE_RANGE` | Thống kê users |
| `stats-new-customers PAGE_ID DATE_RANGE [GROUP]` | Thống kê khách hàng mới |

### Tags, Posts, Users
| Lệnh | Mô tả |
|------|-------|
| `tags-list PAGE_ID` | Liệt kê tất cả tags |
| `posts-list PAGE_ID SINCE UNTIL PAGE SIZE [TYPE]` | Liệt kê bài viết |
| `users-list PAGE_ID` | Liệt kê nhân viên |
| `users-round-robin PAGE_ID` | Cập nhật round robin (stdin: JSON) |

### Khác
| Lệnh | Mô tả |
|------|-------|
| `call-logs PAGE_ID SIP_ID PAGE SIZE [SINCE] [UNTIL]` | Lấy lịch sử cuộc gọi |
| `export-ads-conversations PAGE_ID SINCE UNTIL [OFFSET]` | Export conversations từ ads |
| `upload PAGE_ID FILE_PATH` | Upload media |
| `chat-plugin-send PAGE_ID` | Gửi tin nhắn chat plugin (stdin: JSON) |
| `chat-plugin-messages PAGE_ID CONV_ID [OFFSET]` | Lấy tin nhắn chat plugin |

## Các loại tin nhắn

### Tin nhắn Inbox
```json
{
  "action": "reply_inbox",
  "message": "Nội dung tin nhắn"
}
```

### Inbox với Attachment
```json
{
  "action": "reply_inbox",
  "content_ids": ["content_id_từ_upload"]
}
```

> **Quan trọng**: `message` và `content_ids` là **MUTUALLY EXCLUSIVE** - không được gửi cả hai cùng lúc.

### Trả lời Comment
```json
{
  "action": "reply_comment",
  "message_id": "comment_id",
  "message": "Nội dung trả lời"
}
```

### Private Reply
```json
{
  "action": "private_replies",
  "post_id": "post_id",
  "message_id": "comment_id",
  "message": "Tin nhắn riêng tư"
}
```

## Tính năng an toàn

- **Bảo vệ ghi**: Tất cả thao tác ghi yêu cầu `CONFIRM_WRITE=YES`
- **Bảo mật token**: Token được URL-encode tự động
- **Xác thực**: Thông báo lỗi rõ ràng khi thiếu tham số bắt buộc

## Tham chiếu API

Xem đầy đủ OpenAPI specification tại `references/openapi-pancake.yaml`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suminhthanh",
  "slug": "pancake-skills",
  "displayName": "pancake-skills",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770131592288,
    "commit": "https://github.com/clawdbot/skills/commit/cfadc3379b35bce7141f534268fc8568bf29e83c"
  },
  "history": []
}
```

### references/openapi-pancake.yaml

```yaml
openapi: 3.0.0
info:
  title: Pancake API Library
  version: 1.0.0
  description: >
    API for retrieving page data, generating access tokens, and listing conversations on Pancake platform.
  contact:
    name: Pancake Support
    url: 'https://www.pancake.biz/contact'

servers:
  - url: 'https://pages.fm/api/v1'
    description: User's API
  - url: 'https://pages.fm/api/public_api/v1'
    description: Page's API v1
  - url: 'https://pages.fm/api/public_api/v2'
    description: Page's API v2

tags:
  - name: Pages
    description: Page management and access tokens
  - name: Conversations
    description: Customer conversations
  - name: Messages
    description: Operations related to chat messages
  - name: Statistics
    description: Advertising campaign and ad report statistics APIs
  - name: Statistics - User
    description: APIs related to user (staff) performance statistics across single or multiple pages

paths:
  /pages:
    get:
      servers:
        - url: 'https://pages.fm/api/v1'
          description: User's API (default for list pages)
      tags:
        - Pages
      summary: List pages
      description: Get list pages for the authenticated account
      security:
        - UserAccessToken: []
      parameters:
        - name: access_token
          in: query
          required: true
          schema:
            type: string
          description: Pancake user access token for authentication.
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: object
                properties:
                  pages:
                    type: array
                    items:
                      $ref: '#/components/schemas/Page'

  /pages/{page_id}/generate_page_access_token:
    post:
      servers:
        - url: 'https://pages.fm/api/v1'
          description: User's API (default for list pages)
      tags:
        - Pages
      summary: Generate page_access_token
      description: "Generate or refresh page_access_token by the admin's access_token of page. Page Access Token used to authenticate public APIs on behalf of a Page. The page's admin can retrieve this token from the Pancake interface by going to: Page's settings → Tools. This token does not expire unless it is manually deleted or renewed. An API key is a token that you provide when making API calls. Include the token in a query parameter called page_access_token."
      security:
        - UserAccessToken: []
      parameters:
        - name: page_id
          in: query
          required: true
          schema:
            type: string
          description: ID of the customer's page.
        - name: access_token
          in: query
          required: true
          schema:
            type: string
          description: Pancake user access token with admin rights to the page.
      responses:
        '200':
          description: Token generated successfully

  /pages/{page_id}/conversations:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v2'
          description: Page's API v2
      tags:
        - Conversations
      summary: Conversations
      description: Get a list of the latest 60 conversations. Put the `last_conversation_id` parameter to get more conversations.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token of the page for authentication.
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: Unique ID of the customer's page.
        - name: last_conversation_id
          in: query
          required: false
          schema:
            type: string
          description: "The `last_conversation_id` parameter represents the ID of a conversation. If this parameter is not provided, the system returns the 60 most recently updated conversations. If you provide the ID of the last conversation from the previous call, the system returns the next 60 older conversations."
        - name: tags
          in: query
          required: false
          schema:
            type: string
          description: Filter conversations by tag IDs (comma-separated).
        - name: type
          in: query
          required: false
          schema:
            type: array
            items:
              type: string
          description: Filter by conversation types (e.g. INBOX, COMMENT).
        - name: post_ids
          in: query
          required: false
          schema:
            type: array
            items:
              type: string
          description: Filter by post IDs (for comment-based conversations).
        - name: since
          in: query
          required: false
          schema:
            type: integer
          description: Filter from a specific timestamp (in seconds).
        - name: until
          in: query
          required: false
          schema:
            type: integer
          description: Filter up to a specific timestamp (in seconds).
        - name: unread_first
          in: query
          required: false
          schema:
            type: boolean
          description: Prioritize unread conversations.
        - name: order_by
          in: query
          required: false
          schema:
            type: string
            enum: [inserted_at, updated_at]
          description: Sort by insertion or update time.
      responses:
        '200':
          description: List of conversations
          content:
            application/json:
              schema:
                type: object
                properties:
                  conversations:
                    type: array
                    items:
                      $ref: '#/components/schemas/Conversation'

  /pages/{page_id}/conversations/{conversation_id}/tags:
    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Conversations
      summary: Conversation's tag
      description: Add or remove a tag from a conversation
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: Unique ID of the customer's page.
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: Unique ID of the conversation to be updated.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token of the page used for authentication.
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - action
                - tag_id
              properties:
                action:
                  type: string
                  enum: [add, remove]
                  description: Action to perform (add or remove tag)
                tag_id:
                  type: string
                  description: ID of the tag to be added or removed.
      responses:
        '200':
          description: Tags updated successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      type: integer
                    description: List of tag IDs after update
                  success:
                    type: boolean
                  timestamp:
                    type: integer
                    description: Operation timestamp
  # Assign staff to a conversation
  /pages/{page_id}/conversations/{conversation_id}/assign:
    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Conversations
      summary: Assign conversation
      description: Assign one or more staff members to a specific conversation
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: Unique ID of the customer's page.
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: Unique ID of the conversation to assign staff to.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token of the page used for authentication.
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - assignee_ids
              properties:
                assignee_ids:
                  type: array
                  description: List of user IDs to assign to the conversation
                  items:
                    type: string
      responses:
        '200':
          description: Conversation assigned successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  assignee_group_id:
                    type: string
                  assignee_ids:
                    type: array
                    items:
                      type: string
                  customers:
                    type: array
                    items:
                      type: object
                      properties:
                        fb_id:
                          type: string
                        id:
                          type: string
                        name:
                          type: string
                  from:
                    type: object
                    properties:
                      email:
                        type: string
                      id:
                        type: string
                      name:
                        type: string
                  seen:
                    type: boolean
                  updated_at:
                    type: string
                    format: date-time

  # Mark a conversation as read
  /pages/{page_id}/conversations/{conversation_id}/read:
    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Conversations
      summary: Mark conversation as read
      description: Mark a conversation as read
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer's page
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the conversation
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token
      responses:
        '200':
          description: Success response
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean

  # Mark a conversation as unread
  /pages/{page_id}/conversations/{conversation_id}/unread:
    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Conversations
      summary: Mark conversation as unread
      description: Mark a conversation as unread
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer's page
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the conversation
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token
      responses:
        '200':
          description: Success response
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean

  # Retrieve message history from a conversation
  /pages/{page_id}/conversations/{conversation_id}/messages:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Messages
      summary: Get messages
      description: Retrieve the list of messages in a conversation. Put the `current_count` parameter to get more messages.
      security:
        - PageAccessToken: []
      parameters:
        - name: current_count
          in: query
          required: false
          schema:
            type: number
          description: Index position to retrieve messages from. Returns 30 messages prior to this index.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the conversation to get messages from
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page to retrieve data from
      responses:
        '200':
          description: List of messages
          content:
            application/json:
              schema:
                type: object
                properties:
                  messages:
                    type: array
                    items:
                      $ref: '#/components/schemas/Message'
          content:
            application/json:
              schema:
                type: object
                properties:
                  messages:
                    type: array
                    items:
                      type: object
                      properties:
                        conversation_id:
                          type: string
                        from:
                          type: object
                          properties:
                            email:
                              type: string
                            id:
                              type: string
                            name:
                              type: string
                        has_phone:
                          type: boolean
                        inserted_at:
                          type: string
                        is_hidden:
                          type: boolean
                        is_removed:
                          type: boolean
                        message:
                          type: string
                        page_id:
                          type: string
                        type:
                          type: string

    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Messages
      summary: Send a message (private reply, inbox, or comment reply)
      description: >
        Send different types of messages to customers:

        - **Inbox Message**: Send normal inbox message. Use **either** `message` **OR** `content_ids` (mutually exclusive).
        
        - **Reply Comment**: reply to a customer's comment        

        - **Private Reply**: send a private reply from a customer's comment (only apply for some platforms like Facebook, Instagram). 

        ⚠️ **IMPORTANT**: `message` and `content_ids` are **MUTUALLY EXCLUSIVE**. Do **NOT** send both simultaneously or API returns error.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of your page. You can take it from [the get list pages API](https://developer.pancake.biz/#/paths/pages/get)
        - name: conversation_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the conversation. You can take it from [the get conversations API](https://developer.pancake.biz/#/paths/pages-page_id--conversations/get)
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (generate in tool settings)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/InboxMessage'
                - $ref: '#/components/schemas/ReplyComment'
                - $ref: '#/components/schemas/PrivateReply'
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  id:
                    type: string
                  message:
                    type: string


#Statistic
  /pages/{page_id}/statistics/pages_campaigns:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: Ads campaign
      description: Retrieve campaign-level statistics for a specific Facebook Page.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page to retrieve data for.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (requires permission to view ad reports).
        - name: since
          in: query
          required: true
          schema:
            type: integer
          description: Start time in Unix timestamp (UTC+0).
        - name: until
          in: query
          required: true
          schema:
            type: integer
          description: End time in Unix timestamp (UTC+0).
      responses:
        '200':
          description: Successful campaign stats response
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    account_id:
                      type: string
                    ad_id:
                      type: string
                    adset_id:
                      type: string
                    budget_remaining:
                      type: string
                    currency:
                      type: string
                    daily_budget:
                      type: string
                    status:
                      type: string

  /pages/{page_id}/statistics/ads:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: Ads
      description: Retrieve ad-level statistics with options by time or by ID.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token
        - name: since
          in: query
          required: true
          schema:
            type: integer
          description: Start time (Unix timestamp)
        - name: until
          in: query
          required: true
          schema:
            type: integer
          description: End time (Unix timestamp)
        - name: type
          in: query
          required: true
          schema:
            type: string
          description: Type of aggregation, one of `by_id` or `by_time`
      responses:
        '200':
          description: Successful ad stats response
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    name:
                      type: string
                    status:
                      type: string
                    currency:
                      type: string
                    reach:
                      type: string
                    impressions:
                      type: string
                    spend:
                      type: string
  /pages/{page_id}/statistics/customer_engagements:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: Engagement
      description: Retrieve engagement statistics for a given page by date range or hour.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page to retrieve engagement statistics for.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (requires permission to view reports).
        - name: date_range
          in: query
          required: true
          schema:
            type: string
          description: Date range for the report (e.g., 27/07/2021 00:00:00 - 26/08/2021 23:59:59)
        - name: by_hour
          in: query
          required: false
          schema:
            type: boolean
          description: Whether to return data aggregated by hour.
        - name: user_ids
          in: query
          required: false
          schema:
            type: string
          description: Comma-separated list of staff user IDs to filter results. Refer to user list API.
      responses:
        '200':
          description: Engagement statistics data
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: object
                    properties:
                      categories:
                        type: array
                        items:
                          type: string
                        description: List of date labels (e.g., "26/8", formatted according to the selected date range and timezone)
                      series:
                        type: array
                        description: Statistical data series corresponding to each category (date label), where each series represents a specific metric (e.g., inbox, comment, total).
                        items:
                          type: object
                          properties:
                            name:
                              type: string
                              description: Metric type (e.g., inbox, comment, total, new_customer_replied)
                            data:
                              type: array
                              items:
                                type: integer
                  statistics:
                    type: array
                    description: Read more detail [Document](https://pke.gg/zlr63yl8)
                    items:
                      type: object
                      properties:
                        hour:
                          type: string
                          format: date-time
                          description: Statistics timestamp, aggregated by hour
                        inbox:
                          type: integer
                          description: Total number of customer engagements via inbox messages (including both new and existing customers). Each customer is counted once per day.
                        comment:
                          type: integer
                          description: Total number of customer engagements via comment messages (including both new and existing customers). Each customer is counted once per day.
                        total:
                          type: integer
                          description: Total number of customer engagements via all message channels (inbox and comments combined). Each customer is counted once per day.
                        new_customer:
                          type: integer
                          description: Number of engagements with new customers (customers who have not previously interacted with the page), including both messages and comments.
                        new_customer_from_inbox:
                          type: integer
                          description: Number of customers who initiated new inbox conversations. Customers are still counted even if they previously interacted via comments.

  /pages/{page_id}/statistics/pages:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: Page
      description: Retrieve general page statistics over time.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (requires permission)
        - name: since
          in: query
          required: true
          schema:
            type: integer
          description: Start time in Unix timestamp (UTC+0)
        - name: until
          in: query
          required: true
          schema:
            type: integer
          description: End time in Unix timestamp (UTC+0)
      responses:
        '200':
          description: Page statistics
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: array
                    items:
                      type: object
                      properties:
                        customer_comment_count:
                          type: integer
                        customer_inbox_count:
                          type: integer
                        hour:
                          type: string
                          format: date-time
                        inbox_interactive_count:
                          type: integer
                        new_customer_count:
                          type: integer
                        new_inbox_count:
                          type: integer
                        page_comment_count:
                          type: integer
                        page_inbox_count:
                          type: integer
                        phone_number_count:
                          type: integer
                        today_uniq_website_referral:
                          type: integer
                        today_website_guest_referral:
                          type: integer
                        uniq_phone_number_count:
                          type: integer

  /pages/{page_id}/statistics/tags:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: Tag
      description: Retrieve tag usage statistics over a specified time range.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token
        - name: since
          in: query
          required: true
          schema:
            type: integer
          description: Start time (Unix timestamp, UTC+0)
        - name: until
          in: query
          required: true
          schema:
            type: integer
          description: End time (Unix timestamp, UTC+0)
      responses:
        '200':
          description: Tag statistics by time range and today summary
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  data:
                    type: object
                    properties:
                      categories:
                        type: array
                        items:
                          type: string
                      series:
                        type: object
                        additionalProperties:
                          type: array
                          items:
                            type: integer
                  data_today:
                    type: object
                    properties:
                      categories:
                        type: array
                        items:
                          type: string
                      series:
                        type: object
                        additionalProperties:
                          type: array
                          items:
                            type: integer
                  tags:
                    type: array
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                        text:
                          type: string
                        color:
                          type: string
                        lighten_color:
                          type: string
                        description:
                          type: string
                          nullable: true

  /pages/{page_id}/statistics/users:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: User
      description: >
        Retrieve detailed interaction statistics for users (staff) of a specific page within a given date range.
        Includes message count, comment count, average response time, and more.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page to retrieve statistics for.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token for the page (generated in the page's tool settings).
        - name: date_range
          in: query
          required: true
          schema:
            type: string
            example: "27/07/2021 00:00:00 - 26/08/2021 23:59:59"
          description: Date range for statistics collection.
      responses:
        '200':
          description: Successful response with user statistics
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true
                  data:
                    type: object
                    properties:
                      statistics:
                        type: object
                        additionalProperties:
                          type: array
                          items:
                            type: object
                            properties:
                              average_response_time:
                                type: integer
                                description: Average response time in milliseconds
                                example: 74276
                              comment_count:
                                type: integer
                                description: Total comment count handled
                                example: 0
                              inbox_count:
                                type: integer
                                description: Total inbox messages handled
                                example: 6
                              phone_number_count:
                                type: integer
                                description: Phone numbers collected
                                example: 0
                              private_reply_count:
                                type: integer
                                description: Number of private replies sent from comments
                                example: 0
                              unique_comment_count:
                                type: integer
                                description: Number of unique customer comments responded to
                                example: 0
                              unique_inbox_count:
                                type: integer
                                description: Number of unique inbox conversations responded to
                                example: 2
                              hour:
                                type: string
                                format: date-time
                                description: Time bucket for statistics
                                example: "2021-07-28T10:00:00"
                      users:
                        type: object
                        additionalProperties:
                          type: object
                          properties:
                            user_name:
                              type: string
                              example: "Quyết Nguyễn"
                            user_fb_id:
                              type: string
                              example: "570423649807405"
                            average_response_time:
                              type: integer
                              example: 588569
                            comment_count:
                              type: integer
                              example: 0
                            inbox_count:
                              type: integer
                              example: 637
                            phone_number_count:
                              type: integer
                              example: 0
                            private_reply_count:
                              type: integer
                              example: 0
                            unique_comment_count:
                              type: integer
                              example: 0
                            unique_inbox_count:
                              type: integer
                              example: 30
                            hour:
                              type: string
                              format: date-time
                              example: "2021-08-26T13:00:00"

  /pages/{page_id}/page_customers:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Statistics
      summary: New customer
      description: >
        Retrieve statistics for new customers over a specified period of time. 
        You can group data by day (default), hour, or page ID.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page to retrieve customer statistics for.
        - name: group_by
          in: query
          required: false
          schema:
            type: string
            enum: [day, hour, page_id]
            default: day
          description: >
            Grouping method for the data:
            - `day`: Returns data grouped by day (default).
            - `hour`: Returns data grouped by hour.
            - `page_id`: Returns data grouped by page ID.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token for the page (retrievable from page settings).
        - name: date_range
          in: query
          required: true
          schema:
            type: string
            example: "20/07/2020 - 20/08/2020"
          description: The date range for which to retrieve statistics.
      responses:
        '200':
          description: Successful response with new customer statistics
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    oneOf:
                      - type: array
                        description: Statistics grouped by day or hour
                        items:
                          type: object
                          properties:
                            date:
                              type: string
                              description: Date or hour of the statistics
                              example: "2020-08-12T16:00:00"
                            new_customer_count:
                              type: integer
                              description: Number of new customers
                              example: 4
                            new_page_inbox_count:
                              type: integer
                              description: Number of new inbox conversations
                              example: 3
                            new_phone_number_count:
                              type: integer
                              description: Number of new phone numbers collected
                              example: 0
                            phone_number_count:
                              type: integer
                              description: Total phone numbers
                              example: 0
                      - type: object
                        description: Statistics grouped by page ID
                        additionalProperties:
                          type: array
                          items:
                            type: object
                            properties:
                              date:
                                type: string
                                description: Date of the statistics
                                example: "2020-08-12"
                              new_customer_count:
                                type: integer
                                example: 0
                              new_page_inbox_count:
                                type: integer
                                example: 1
                              new_phone_number_count:
                                type: integer
                                example: 0
                              phone_number_count:
                                type: integer
                                example: 0
                  success:
                    type: boolean
                    example: true
              
  /pages/{page_id}/export_data:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Export Data
      summary: Export conversations from ads
      description: >
        Export conversations coming from ads within a specified time range. 
        Each request returns up to 60 conversations starting from the given offset.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer page.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Access token of the page (retrievable from page settings).
        - name: since
          in: query
          required: true
          schema:
            type: integer
            format: int64
            example: 1672531200
          description: Start time in UNIX timestamp (UTC+0).
        - name: until
          in: query
          required: true
          schema:
            type: integer
            format: int64
            example: 1675219599
          description: End time in UNIX timestamp (UTC+0).
        - name: action
          in: query
          required: true
          schema:
            type: string
            enum: [conversations_from_ads]
          description: Action type, must be `conversations_from_ads`.
        - name: offset
          in: query
          required: false
          schema:
            type: integer
            default: 0
          description: >
            Offset for pagination. Default is 0. Each call returns up to 60 records.
      responses:
        '200':
          description: Successfully exported conversations
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    description: List of conversations
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: Conversation ID
                        tags:
                          type: array
                          items:
                            type: string
                        from:
                          type: object
                          properties:
                            email:
                              type: string
                              example: "user@example.com"
                            id:
                              type: string
                              description: Facebook user ID
                            name:
                              type: string
                              description: Name of the user
                        inserted_at:
                          type: string
                          format: date-time
                        updated_at:
                          type: string
                          format: date-time
                        customers:
                          type: array
                          items:
                            type: object
                            properties:
                              fb_id:
                                type: string
                              id:
                                type: string
                              name:
                                type: string
                        recent_phone_numbers:
                          type: array
                          items:
                            type: string
                        recent_seen_users:
                          type: array
                          items:
                            type: object
                            properties:
                              fb_id:
                                type: string
                              fb_name:
                                type: string
                              seen_at:
                                type: string
                                format: date-time
                        thread_key:
                          type: string
                        psid:
                          type: string
                        ad_clicks:
                          type: array
                          items:
                            type: string
                        is_banned:
                          type: boolean
                        assignees:
                          type: array
                          items:
                            type: object
                            properties:
                              id:
                                type: string
                              name:
                                type: string
                  success:
                    type: boolean
                    example: true

  /pages/{page_id}/page_customers:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Customers
      summary: Get page customers information
      description: >
        Retrieve customer information for a specific page within a time range. Supports pagination and sorting options.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: The ID of the customer page.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: The access token of the page (can be created in the page settings).
        - name: since
          in: query
          required: true
          schema:
            type: integer
            format: int64
          description: Start time in UNIX timestamp (UTC+0).
        - name: until
          in: query
          required: true
          schema:
            type: integer
            format: int64
          description: End time in UNIX timestamp (UTC+0).
        - name: page_number
          in: query
          required: true
          schema:
            type: integer
            minimum: 1
          description: Current page number (minimum value: 1).
        - name: page_size
          in: query
          required: false
          schema:
            type: integer
            maximum: 100
          description: The size of each page (maximum 100).
        - name: order_by
          in: query
          required: false
          schema:
            type: string
            enum: [inserted_at, updated_at]
            default: inserted_at
          description: Sort order in descending order. Options: `inserted_at` (creation time), `updated_at` (last updated time).
      responses:
        '200':
          description: Successfully retrieved customers information
          content:
            application/json:
              schema:
                type: object
                properties:
                  total:
                    type: integer
                    description: Total number of customers
                    example: 500
                  customers:
                    type: array
                    description: List of customers
                    items:
                      type: object
                      properties:
                        birthday:
                          type: string
                          format: date
                          nullable: true
                          description: Customer's birthday
                        gender:
                          type: string
                          nullable: true
                          description: Customer's gender
                        inserted_at:
                          type: string
                          format: date-time
                          description: Creation time of the customer record
                        lives_in:
                          type: string
                          nullable: true
                          description: Customer's location
                        name:
                          type: string
                          description: Customer's name
                        phone_numbers:
                          type: array
                          items:
                            type: string
                          description: List of phone numbers
                        psid:
                          type: string
                          description: Page-scoped user ID
                        notes:
                          type: array
                          description: Customer notes
                          items:
                            type: object
                            properties:
                              created_at:
                                type: integer
                                format: int64
                                description: Creation time in UNIX timestamp (milliseconds)
                              created_by:
                                type: object
                                description: Information about the user who created the note
                                properties:
                                  fb_id:
                                    type: string
                                    description: Facebook ID
                                  fb_name:
                                    type: string
                                    description: Facebook name
                                  uid:
                                    type: string
                                    description: System user ID
                              edit_history:
                                type: array
                                description: History of edits
                                items:
                                  type: object
                              id:
                                type: string
                                description: Note ID
                              images:
                                type: array
                                description: List of images attached to the note
                                items:
                                  type: string
                              links:
                                type: array
                                description: List of links attached to the note
                                items:
                                  type: string
                              message:
                                type: string
                                description: Content of the note
                              order_id:
                                type: string
                                description: Related order ID
                              removed_at:
                                type: integer
                                format: int64
                                nullable: true
                                description: Time the note was removed (if applicable)
                              updated_at:
                                type: integer
                                format: int64
                                nullable: true
                                description: Time the note was last updated (if applicable)
                  success:
                    type: boolean
                    example: true

  /pages/{page_id}/page_customers/{page_customer_id}:
    put:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Customers
      summary: Update customer information
      description: >
        Update details of a specific customer on a page.  
        The customer ID can be obtained from the **Page customers** API.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: The ID of the page.
        - name: page_customer_id
          in: path
          required: true
          schema:
            type: UUID
          description: The ID of the customer to update.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: The page access token (can be created in the page settings or retrieved from the List Pages API).
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                changes:
                  type: object
                  description: Fields to update for the customer
                  properties:
                    gender:
                      type: string
                      enum: [male, female, unknown]
                      description: The customer's gender
                    birthday:
                      type: string
                      format: date
                      description: The customer's birthday in format YYYY-MM-DD
                    phone_numbers:
                      type: array
                      description: List of phone numbers
                      items:
                        type: string
                    name:
                      type: string
                      description: The customer's name
      responses:
        '200':
          description: Successfully updated the customer information
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true

  /pages/{page_id}/page_customers/{page_customer_id}/notes:
    post:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Customers
      summary: Add a new customer note
      description: Add a new text note for a specific customer.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page
        - name: page_customer_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer (can be retrieved from API Page customers)
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                message:
                  type: string
                  description: Note content (currently supports text only)
                  example: "This customer prefers afternoon calls."
      responses:
        '200':
          description: Successfully added a note
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true

    put:
      tags:
        - Customers
      summary: Update a customer note
      description: Update an existing note for a specific customer.
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page
        - name: page_customer_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer (can be retrieved from API Page customers)
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                note_id:
                  type: string
                  description: ID of the note to update
                message:
                  type: string
                  description: Updated note content (currently supports text only)
                  example: "Updated note: prefers email communication."
      responses:
        '200':
          description: Successfully updated the note
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true

    delete:
      tags:
        - Customers
      summary: Delete a customer note
      description: Delete an existing note for a specific customer.
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the page
        - name: page_customer_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer (can be retrieved from API Page customers)
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                note_id:
                  type: string
                  description: ID of the note to delete
      responses:
        '200':
          description: Successfully deleted the note
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true



  /pages/{page_id}/sip_call_logs:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Call logs
      summary: Retrieve call logs
      description: >
        Get the list of call history for a specific page.  
        Requires the page ID and access token.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: The ID of the page.
        - name: id
          in: query
          required: true
          schema:
            type: string
          description: The ID of the SIP package.
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: The page access token (can be created in the page settings).
        - name: page_number
          in: query
          required: true
          schema:
            type: integer
            minimum: 1
          description: Current page number (minimum is 1).
        - name: page_size
          in: query
          required: true
          schema:
            type: integer
            maximum: 30
          description: Number of records per page (maximum is 30).
        - name: since
          in: query
          required: false
          schema:
            type: integer
            format: int64
          description: Start time (in Unix timestamp, seconds, UTC+0).
        - name: until
          in: query
          required: false
          schema:
            type: integer
            format: int64
          description: End time (in Unix timestamp, seconds, UTC+0).
      responses:
        '200':
          description: Successfully retrieved call logs
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      type: object
                      properties:
                        call_id:
                          type: string
                          description: The unique identifier for the call
                        caller:
                          type: string
                          description: The caller's phone number
                        callee:
                          type: string
                          description: The callee's phone number
                        start_time:
                          type: string
                          format: date-time
                          description: Start time of the call
                        duration:
                          type: integer
                          description: Duration of the call in seconds
                        status:
                          type: string
                          description: Call status (e.g., completed, missed)
                  success:
                    type: boolean
                    example: true

  /pages/{page_id}/tags:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Tags
      summary: Get list tags
      description: Retrieve a list of tags for a specific page.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer’s page
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      responses:
        '200':
          description: Successfully retrieved tags
          content:
            application/json:
              schema:
                type: object
                properties:
                  tags:
                    type: array
                    description: List of tags for the page
                    items:
                      type: object
                      properties:
                        id:
                          type: integer
                          description: Unique ID of the tag
                          example: 0
                        text:
                          type: string
                          description: Name of the tag
                          example: "Kiểm hàng"
                        color:
                          type: string
                          description: Main color code of the tag
                          example: "#4b5577"
                        lighten_color:
                          type: string
                          description: Lightened color version
                          example: "#c9ccd6"

  /pages/{page_id}/posts:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Posts
      summary: Get posts
      description: Retrieve a list of posts for a specific page.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer’s page
        - name: since
          in: query
          required: true
          schema:
            type: integer
          description: Start time (Unix timestamp in seconds UTC+0)
        - name: until
          in: query
          required: true
          schema:
            type: integer
          description: End time (Unix timestamp in seconds UTC+0)
        - name: page_number
          in: query
          required: true
          schema:
            type: integer
          description: Current page number (minimum 1)
        - name: page_size
          in: query
          required: true
          schema:
            type: integer
          description: Page size (maximum 30)
        - name: page_access_token
          in: query
          required: true
          schema:
            type: string
          description: Page access token (can be created in the page settings)
        - name: type
          in: query
          required: false
          schema:
            type: string
            enum: [video, photo, text, livestream]
          description: Filter posts by type
      responses:
        '200':
          description: Successfully retrieved posts
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true
                  total:
                    type: integer
                    description: Total number of posts
                    example: 200
                  posts:
                    type: array
                    description: List of posts
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: Unique ID of the post
                          example: "256469571178082_1719461745119729"
                        page_id:
                          type: string
                          description: ID of the page
                          example: "256469571178082"
                        from:
                          type: object
                          description: Post creator
                          properties:
                            id:
                              type: string
                              example: "5460527857372996"
                            name:
                              type: string
                              example: "Djamel Belkessa"
                        message:
                          type: string
                          description: Post content
                          example: "edit review là 1 nghệ thuật"
                        type:
                          type: string
                          description: Post type
                          example: "rating"
                        inserted_at:
                          type: string
                          format: date-time
                          description: Post creation timestamp
                          example: "2022-08-22T03:09:27"
                        comment_count:
                          type: integer
                          description: Number of comments
                          example: 0
                        reactions:
                          type: object
                          description: Post reactions
                          properties:
                            angry_count:
                              type: integer
                              description: Number of angry
                              example: 1
                            care_count: 
                              type: integer
                              description: Number of care
                              example: 2
                            haha_count:
                              type: integer
                              description: Number of haha
                              example: 1
                            like_count: 
                              type: integer
                              description: Number of like
                              example: 111
                            love_count: 
                              type: integer
                              description: Number of love
                              example: 14
                            sad_count:
                              type: integer
                              description: Number of sad
                              example: 12
                            wow_count: 
                              type: integer
                              description: Number of wow
                              example: 17
                        phone_number_count:
                          type: integer
                          description: Number of phone numbers in post
                          example: 0

#Users
  /pages/{page_id}/users:
    get:
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      tags:
        - Users
      summary: Get list of users
      description: Retrieve the list of users for a specific page.
      security:
        - PageAccessToken: []
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer’s page
        - name: page_access_token
          in: query
          required: false
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      responses:
        '200':
          description: Successfully retrieved user list
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                    example: true
                  users:
                    type: array
                    description: Active users of the page
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: User UUID
                          example: "c4bafd84-7b96-4f28-b59a-031f17c32ddf"
                        name:
                          type: string
                          description: User name
                          example: "Anh Ngoc Nguyen"
                        status:
                          type: string
                          description: User availability status
                          example: "available"
                        fb_id:
                          type: string
                          description: Facebook ID of the user
                          example: "116256249766099"
                        page_permissions:
                          type: object
                          nullable: true
                          properties:
                            permissions:
                              type: array
                              items:
                                type: integer
                              example: [100, 71, 81]
                        status_in_page:
                          type: string
                          description: User’s status in the page
                          example: "active"
                        is_online:
                          type: boolean
                          description: Whether user is online
                          example: false
                  disabled_users:
                    type: array
                    description: List of disabled users
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: User UUID
                          example: "69586d78-dd37-4d25-ad2b-0716697b1c34"
                        name:
                          type: string
                          description: User name
                          example: "Khanh khanh"
                        fb_id:
                          type: string
                          description: Facebook ID of the user
                          example: "1736243166628197"
                  round_robin_users:
                    type: object
                    description: Users assigned for round robin
                    properties:
                      comment:
                        type: array
                        items:
                          type: string
                          description: User UUIDs for comments
                        example: ["79d4e769-ac31-4821-8304-d6e251d532e9"]
                      inbox:
                        type: array
                        items:
                          type: string
                          description: User UUIDs for inbox
                        example: ["fb5ff8ed-434b-4d4b-a213-b595b242b81a"]

  /pages/{page_id}/round_robin_users:
    post:
      tags:
        - Users
      summary: Update round robin users
      description: |
        Update the list of users assigned to the round robin system for message and comment handling.  
        To get the current list of selected users, use the `GET /pages/{page_id}/users` API, which returns the field `round_robin_users`.
      security:
        - PageAccessToken: []
      servers:
        - url: 'https://pages.fm/api/public_api/v1'
          description: Page's API v1
      parameters:
        - name: page_id
          in: path
          required: true
          schema:
            type: string
          description: ID of the customer’s page
        - name: page_access_token
          in: query
          required: false
          schema:
            type: string
          description: Page access token (can be created in the page settings)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                inbox:
                  type: array
                  description: List of user IDs selected for message assignments
                  items:
                    type: string
                  example: ["79d4e769-ac31-4821-8304-d6e251d532e9", "fb5ff8ed-434b-4d4b-a213-b595b242b81a"]
                comment:
                  type: array
                  description: List of user IDs selected for comment assignments
                  items:
                    type: string
                  example: ["79d4e769-ac31-4821-8304-d6e251d532e9"]
      responses:
        '200':
          description: Successfully updated round robin users
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string
                    example: "Cài đặt đã được cập nhật thành công"
                  success:
                    type: boolean
                    example: true

#Page content
  /pages/{page_id}/upload_contents:
      post:
        summary: Upload media content
        tags:
          - Page's Contents
        description: >
          This endpoint allows uploading a file (e.g., image, video) to a Page.<br>
          The request must include a valid `page_access_token` in the query string.<br>


          Video size limit:<br>
            `Shopee`: maximum 30MB<br>
            `Whatsapp Official`: maximum 16MB<br>
            `Lazada`: maximum 100MB<br>
            `Other`: maximum 25MB

        security:
          - PageAccessToken: []
        servers:
          - url: 'https://pages.fm/api/public_api/v1'
            description: Page's API v1
        parameters:
          - name: page_id
            in: path
            required: true
            description: ID of the Page to upload the content to.
            schema:
              type: string
          - name: page_access_token
            in: query
            required: true
            description: Page Access Token obtained from **Settings → Tools**.
            schema:
              type: string
        requestBody:
          required: true
          content:
            multipart/form-data:
              schema:
                type: object
                properties:
                  file:
                    type: string
                    format: binary
                    description: The file to upload.
        responses:
          '200':
            description: Successful upload
            content:
              application/json:
                schema:
                  type: object
                  properties:
                    id:
                      type: string
                      example: HXrxioWFIc5DFwffhmOVHspLuMwpWCXfWDoBxiov6DLa3MvakLeGpLQAly7oHDvZT66VEhnYG4zQEi2MhEzhlg
                    attachment_type:
                      description: Supported attachment types (PHOTO, VIDEO, DOCUMENT, AUDIO_ATTACHMENT_ID).
                      type: string
                      example: 'PHOTO'
                    success:
                      type: boolean
                      example: true
#Chat-plugin
  /pke_chat_plugin/messages:
    post:
      tags:
        - Chat Plugin
      servers:
        - url: 'https://pages.fm/api/v1'
      summary: Send message or create a new conversation
      description: |
        Send a message or create a new conversation to a customer through Pancake Chat Plugin.
        Supports text messages and attachments (e.g. images).
      parameters:
        - name: page_id
          in: query
          required: true
          description: Page ID of the chat plugin
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - from_id
                - dummy_id
                - inserted_at
              properties:
                message:
                  type: string
                  description: Text message content
                  example: Hello! How can I help you?
                dummy_id:
                  type: number
                  description: Client-side unique ID for tracking the message
                  example: 1765875902892
                extra_info:
                  type: object
                  description: Additional metadata
                  example: {}
                name:
                  type: string
                  description: Sender display name
                  example: Web_1619912441
                conversation_id:
                  type: string
                  description: Conversation ID. To create a new conversation you need set conversation_id is `null` 
                  example: web_1664524051101747_web_xxxxxxxxx
                from_id:
                  type: string
                  description: Sender ID
                  example: web_xxxxxxxxx
                replied_message_id:
                  type: string
                  nullable: true
                  description: ID of the message being replied to
                  example: null
                inserted_at:
                  type: number
                  description: Client timestamp in milliseconds
                  example: 1765875902892
                attachments:
                  type: array
                  description: List of attachments
                  items:
                    type: object
                    required:
                      - id
                      - name
                      - url
                      - type
                      - mime_type
                    properties:
                      id:
                        type: string
                        example: 1231231312_acac
                      name:
                        type: string
                        example: anh.png
                      url:
                        type: string
                        format: uri
                        example: https://cdn-icons-png.flaticon.com/512/9584/9584876.png
                      type:
                        type: string
                        description: Attachment type
                        example: photo
                      mime_type:
                        type: string
                        example: image/png
                      size:
                        type: number
                        description: File size in bytes
                        example: 33254
                      width:
                        type: number
                        description: Image width
                        example: 512
                      height:
                        type: number
                        description: Image height
                        example: 512
      responses:
        "200":
          description: Message sent successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                    description: Message ID
                    example: web_1664524051101747_xxxxxxxxx
                  success:
                    type: boolean
                    example: true
                  conversation_id:
                    type: string
                    example: web_1664524051101747_web_xxxxxxxxx
                  from_id:
                    type: string
                    example: web_xxxxxxxxx
                  dummy_id:
                    type: number
                    example: 1765875902892  

    get:
      tags:
        - Chat Plugin
      servers:
        - url: 'https://pages.fm/api/v1'
      summary: Get messages of a conversation
      description: |
        Retrieve message history of a specific conversation in Pancake Chat Plugin.
        Supports pagination via offset.
      parameters:
        - name: conversation_id
          in: query
          required: true
          description: Conversation ID to fetch messages
          schema:
            type: string
            example: web_1664524051101747_web_xxxxxxxxx
        - name: page_id
          in: query
          required: true
          description: Page ID of the chat plugin
          schema:
            type: string
            example: web_1664524051101747
        - name: offset
          in: query
          required: false
          description: Offset for pagination
          schema:
            type: integer
            example: 0
      responses:
        "200":
          description: Messages retrieved successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  messages:
                    type: array
                    description: List of messages in the conversation
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          example: web_1664524051101747_xxxxxxxxx
                        message:
                          type: string
                          description: Message content (HTML format)
                          example: "<div>Hello</div>"
                        original_message:
                          type: string
                          description: Plain text message content
                          example: Hello
                        type:
                          type: string
                          description: Message type
                          example: INBOX
                        seen:
                          type: boolean
                          example: true
                        show_info:
                          type: boolean
                          example: true
                        from:
                          type: object
                          description: Sender information
                          properties:
                            id:
                              type: string
                              example: web_1664524051101747
                            name:
                              type: string
                              example: Pancake Team
                            admin_id:
                              type: string
                              nullable: true
                              example: web_1664524051101747
                            admin_name:
                              type: string
                              nullable: true
                              example: BotcakeAI
                        inserted_at:
                          type: string
                          format: date-time
                          example: "2025-12-13T04:59:23.856000"
                        page_id:
                          type: string
                          example: web_1664524051101747
                        conversation_id:
                          type: string
                          example: web_1664524051101747_web_xxxxxxxxx
                        attachments:
                          type: array
                          description: Attachments associated with the message
                          items:
                            type: object
                            properties:
                              type:
                                type: string
                                example: link
                              title:
                                type: string
                                example: Phụ kiện thời trang 07 | Webcake
                              description:
                                type: string
                                example: Phụ kiện thời trang 07 | Webcake
                              link:
                                type: string
                                format: uri
                                example: https://netfull.online/
                              image:
                                type: object
                                properties:
                                  url:
                                    type: string
                                    format: uri
                                    example: https://content.pancake.vn/xxx.png
                              is_web_source:
                                type: boolean
                                example: true
                        has_phone:
                          type: boolean
                          example: false
                        is_removed:
                          type: boolean
                          example: false
                        is_hidden:
                          type: boolean
                          example: false
                        message_tags:
                          type: array
                          items:
                            type: string
                        user_likes:
                          type: boolean
                          example: false
                  can_request_feedback:
                    type: boolean
                    description: Indicates whether feedback can be requested
                    example: true
components:
  securitySchemes:
    UserAccessToken:
      type: apiKey
      name: access_token
      in: query
      description: >
        User Access Token uniquely identifies an individual user.

        You can find this token in Pancake under: **Account → Personal Settings**.

        This token is valid for up to 90 days or until the user logs out.
        
        ![How to get User access token?](https://statics.pancake.vn/pancake-docs/2025/3/20/Screenshot%202025-03-20%20at%2014.20.51.png)

    PageAccessToken:
      type: apiKey
      name: page_access_token
      in: query
      description: >
        Page Access Token used to authenticate public APIs on behalf of a Page.

        The page's administer can retrieve this token from the Pancake interface by going to:
        **Settings → Tools** or call the Generate page_access_token API.

        This token does not expire unless it is manually deleted or renewed.

        ![How to get Page access token?](https://statics.pancake.vn/pancake-docs/2025/3/20/Screenshot%202025-03-20%20at%2014.30.53.png)

  schemas:
    Page:
      type: object
      properties:
        id:
          type: string
        platform:
          type: string
        name:
          type: string
        avatar_url:
          type: string
          format: uri

    Conversation:
      type: object
      properties:
        id:
          type: string
        type:
          type: string
          enum: [INBOX, COMMENT, LIVESTREAM]
        page_uid:
          type: string
        updated_at:
          type: string
          format: date-time
        inserted_at:
          type: string
          format: date-time
        tags:
          type: array
          items:
            type: string
        last_message:
          type: object
          properties:
            text:
              type: string
            sender:
              type: string
            created_at:
              type: string
              format: date-time
        participants:
          type: array
          items:
            type: object
            properties:
              name:
                type: string
              email:
                type: string
              phone:
                type: string
    Message:
      type: object
      description: Schema representing a single message within a conversation.
      properties:
        conversation_id:
          type: string
          description: ID of the conversation this message belongs to.
        from:
          type: object
          description: Information about the message sender.
          properties:
            email:
              type: string
              description: Sender's email address.
            id:
              type: string
              description: Unique identifier of the sender.
            name:
              type: string
              description: Sender's display name.
        has_phone:
          type: boolean
          description: Whether the sender has an associated phone number.
        inserted_at:
          type: string
          format: date-time
          description: Timestamp when the message was inserted.
        is_hidden:
          type: boolean
          description: Indicates if the message is hidden.
        is_removed:
          type: boolean
          description: Indicates if the message was removed.
        message:
          type: string
          description: Content of the message.
        page_id:
          type: string
          description: ID of the page associated with this message.
        type:
          type: string
          description: Message type (e.g., text, image, system).

    PrivateReply:
      title: Private Reply
      type: object
      required: [action, post_id, message_id, message]
      properties:
        action:
          type: string
          enum: [private_replies]
        post_id:
          type: string
          description: ID of the post containing the comment
        message_id:
          type: string
          description: ID of the comment you want to send message from
        from_id:
          type: string
          description: Unique identifier of the sender (from.id)
        message:
          type: string
          description: Content of the message
    InboxMessage:
      title: Inbox Message
      type: object
      required: [action, message]
      properties:
        action:
          type: string
          enum: [reply_inbox]
        message:
          type: string
          description: |
            **Text content of the inbox message**
            
            ⚠️ **MUTUALLY EXCLUSIVE with `content_ids`**: 
            - Use `message` for **text-only** messages
            - Use `content_ids` for **media/template** messages
            - **DO NOT send both** → API returns **500 error**
        content_ids:
          type: array
          description: List of content_ids you want to send. Content_id is generated from [the content upload API](https://developer.pancake.biz/#/paths/pages-page_id--upload_contents/post)
    ReplyComment:
      title: Reply Comment
      type: object
      required: [action, message_id, message]
      properties:
        action:
          type: string
          enum: [reply_comment]
        message_id:
          type: string
          description: ID of the comment you want to reply to
        message:
          type: string
          description: Content of the reply message
        content_ids:
          type: array
          description: List of content_ids you want to send. Content_id is generated from [the content upload API](https://developer.pancake.biz/#/paths/pages-page_id--upload_contents/post)
        mentions:
          type: array
          items:
            type: object
            properties:
              psid:
                type: string
                description: Customer's PSID
              name:
                type: string
                description: Customer's name
              offset:
                type: integer
              length:
                type: integer
```

### scripts/common.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# ============================================================================
# Pancake API - Common Utilities
# ============================================================================
# Shared functions for Pancake API scripts.
# This file MUST be sourced by domain-specific scripts.
#
# Required environment variables:
#   PAGE_ACCESS_TOKEN: Page access token (for page-scoped endpoints)
#   or
#   USER_ACCESS_TOKEN: User access token (for user-scoped endpoints)
#
# Optional environment variables:
#   PANCAKE_BASE_URL: Override default base URL (default: https://pages.fm)
#   CONFIRM_WRITE: Set to "YES" to allow write operations
# ============================================================================

# Default base URL
PANCAKE_BASE_URL="${PANCAKE_BASE_URL:-https://pages.fm}"

# ============================================================================
# require_env - Validate required environment variable
# ============================================================================
# Usage: require_env VAR_NAME
# Exit code: 2 if variable is not set
# ============================================================================
require_env() {
  local name="$1"
  if [[ -z "${!name:-}" ]]; then
    echo "Missing env var: $name" >&2
    exit 2
  fi
}

# ============================================================================
# confirm_write - Safety guardrail for write operations
# ============================================================================
# Call this at the start of any POST/PUT/PATCH/DELETE operation
# Exit code: 3 if CONFIRM_WRITE is not set to "YES"
# ============================================================================
confirm_write() {
  if [[ "${CONFIRM_WRITE:-}" != "YES" ]]; then
    echo "Write operation blocked. Set CONFIRM_WRITE=YES to proceed." >&2
    exit 3
  fi
}

# ============================================================================
# url_encode - URL encode a string using Python
# ============================================================================
# Usage: url_encode "string to encode"
# ============================================================================
url_encode() {
  python3 -c "import urllib.parse; print(urllib.parse.quote('$1', safe=''))"
}

# ============================================================================
# pancake_request - Make authenticated HTTP request to Pancake API
# ============================================================================
# Usage: pancake_request METHOD PATH [BODY]
#   METHOD: HTTP method (GET, POST, PUT, PATCH, DELETE)
#   PATH: API path (e.g., /api/public_api/v1/pages/{page_id}/conversations)
#   BODY: Optional JSON body for write operations
#
# Automatically appends page_access_token or access_token based on endpoint
# ============================================================================
pancake_request() {
  local method="$1"
  local path="$2"
  local body="${3:-}"

  local url="${PANCAKE_BASE_URL}${path}"

  # Determine which token to use based on the path
  local token_param=""
  if [[ "$path" == *"/api/v1/pages"* ]] && [[ "$path" != *"/api/public_api/"* ]]; then
    # User API endpoints use access_token
    require_env USER_ACCESS_TOKEN
    local encoded_token
    encoded_token=$(url_encode "$USER_ACCESS_TOKEN")
    token_param="access_token=${encoded_token}"
  else
    # Page API endpoints use page_access_token
    require_env PAGE_ACCESS_TOKEN
    local encoded_token
    encoded_token=$(url_encode "$PAGE_ACCESS_TOKEN")
    token_param="page_access_token=${encoded_token}"
  fi

  # Append token to URL
  if [[ "$url" == *"?"* ]]; then
    url="${url}&${token_param}"
  else
    url="${url}?${token_param}"
  fi

  # Build curl command
  local curl_args=(-s -X "$method")

  if [[ -n "$body" ]]; then
    curl_args+=(-H "Content-Type: application/json" -d "$body")
  fi

  curl_args+=("$url")

  curl "${curl_args[@]}"
}

# ============================================================================
# pancake_request_user - Make authenticated HTTP request using User API
# ============================================================================
# Usage: pancake_request_user METHOD PATH [BODY]
# Always uses USER_ACCESS_TOKEN
# ============================================================================
pancake_request_user() {
  local method="$1"
  local path="$2"
  local body="${3:-}"

  require_env USER_ACCESS_TOKEN

  local url="${PANCAKE_BASE_URL}${path}"
  local encoded_token
  encoded_token=$(url_encode "$USER_ACCESS_TOKEN")

  # Append token to URL
  if [[ "$url" == *"?"* ]]; then
    url="${url}&access_token=${encoded_token}"
  else
    url="${url}?access_token=${encoded_token}"
  fi

  # Build curl command
  local curl_args=(-s -X "$method")

  if [[ -n "$body" ]]; then
    curl_args+=(-H "Content-Type: application/json" -d "$body")
  fi

  curl_args+=("$url")

  curl "${curl_args[@]}"
}

# ============================================================================
# pancake_request_page - Make authenticated HTTP request using Page API
# ============================================================================
# Usage: pancake_request_page METHOD PATH [BODY]
# Always uses PAGE_ACCESS_TOKEN
# ============================================================================
pancake_request_page() {
  local method="$1"
  local path="$2"
  local body="${3:-}"

  require_env PAGE_ACCESS_TOKEN

  local url="${PANCAKE_BASE_URL}${path}"
  local encoded_token
  encoded_token=$(url_encode "$PAGE_ACCESS_TOKEN")

  # Append token to URL
  if [[ "$url" == *"?"* ]]; then
    url="${url}&page_access_token=${encoded_token}"
  else
    url="${url}?page_access_token=${encoded_token}"
  fi

  # Build curl command
  local curl_args=(-s -X "$method")

  if [[ -n "$body" ]]; then
    curl_args+=(-H "Content-Type: application/json" -d "$body")
  fi

  curl_args+=("$url")

  curl "${curl_args[@]}"
}

# ============================================================================
# pancake_upload - Upload file to Pancake
# ============================================================================
# Usage: pancake_upload PAGE_ID FILE_PATH
# ============================================================================
pancake_upload() {
  local page_id="$1"
  local file_path="$2"

  require_env PAGE_ACCESS_TOKEN

  local encoded_token
  encoded_token=$(url_encode "$PAGE_ACCESS_TOKEN")
  local url="${PANCAKE_BASE_URL}/api/public_api/v1/pages/${page_id}/upload_contents?page_access_token=${encoded_token}"

  curl -s -X POST -F "file=@${file_path}" "$url"
}
```

### scripts/pancake.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=common.sh
source "$DIR/common.sh"

# ============================================================================
# Pancake API Script
# ============================================================================
# Unified script for interacting with Pancake platform APIs.
#
# Usage: bash scripts/pancake.sh <command> [args...]
#
# Commands are organized by domain:
#   - pages: Page management
#   - conversations: Conversation management
#   - messages: Message operations
#   - customers: Customer management
#   - statistics: Analytics and statistics
#   - tags: Tag management
#   - posts: Post management
#   - users: User/staff management
#   - call-logs: SIP call logs
#   - export: Data export
#   - upload: File upload
#   - chat-plugin: Chat plugin operations
# ============================================================================

cmd="${1:-}"
shift || true

case "$cmd" in

  # ==========================================================================
  # PAGES
  # ==========================================================================

  # List all pages for the authenticated user
  # Usage: pancake.sh pages-list
  pages-list)
    require_env USER_ACCESS_TOKEN
    pancake_request_user GET "/api/v1/pages"
    ;;

  # Generate page access token
  # Usage: pancake.sh pages-generate-token PAGE_ID
  pages-generate-token)
    require_env USER_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    pancake_request_user POST "/api/v1/pages/${page_id}/generate_page_access_token"
    ;;

  # ==========================================================================
  # CONVERSATIONS
  # ==========================================================================

  # List conversations for a page
  # Usage: pancake.sh conversations-list PAGE_ID [QUERY_STRING]
  # Example: pancake.sh conversations-list 123456 "?tags=1,2&type=INBOX"
  conversations-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    qs="${2:-}"
    if [[ -n "$qs" && "$qs" != "?"* ]]; then
      qs="?${qs}"
    fi
    pancake_request_page GET "/api/public_api/v2/pages/${page_id}/conversations${qs}"
    ;;

  # Add or remove a tag from a conversation
  # Usage: echo '{"action":"add","tag_id":"123"}' | pancake.sh conversations-tag PAGE_ID CONVERSATION_ID
  conversations-tag)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    body="$(cat)"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/tags" "$body"
    ;;

  # Assign staff to a conversation
  # Usage: echo '{"assignee_ids":["user1","user2"]}' | pancake.sh conversations-assign PAGE_ID CONVERSATION_ID
  conversations-assign)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    body="$(cat)"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/assign" "$body"
    ;;

  # Mark conversation as read
  # Usage: pancake.sh conversations-read PAGE_ID CONVERSATION_ID
  conversations-read)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/read"
    ;;

  # Mark conversation as unread
  # Usage: pancake.sh conversations-unread PAGE_ID CONVERSATION_ID
  conversations-unread)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/unread"
    ;;

  # ==========================================================================
  # MESSAGES
  # ==========================================================================

  # Get messages from a conversation
  # Usage: pancake.sh messages-list PAGE_ID CONVERSATION_ID [CURRENT_COUNT]
  messages-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    current_count="${3:-}"
    qs=""
    if [[ -n "$current_count" ]]; then
      qs="&current_count=${current_count}"
    fi
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/messages?${qs}"
    ;;

  # Send a message (inbox, comment reply, or private reply)
  # Usage: echo '{"action":"reply_inbox","message":"Hello!"}' | pancake.sh messages-send PAGE_ID CONVERSATION_ID
  messages-send)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    body="$(cat)"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/conversations/${conversation_id}/messages" "$body"
    ;;

  # ==========================================================================
  # CUSTOMERS
  # ==========================================================================

  # List page customers
  # Usage: pancake.sh customers-list PAGE_ID SINCE UNTIL PAGE_NUMBER [PAGE_SIZE] [ORDER_BY]
  customers-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    page_number="${4:?PAGE_NUMBER required}"
    page_size="${5:-20}"
    order_by="${6:-inserted_at}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/page_customers?since=${since}&until=${until}&page_number=${page_number}&page_size=${page_size}&order_by=${order_by}"
    ;;

  # Update customer information
  # Usage: echo '{"changes":{"name":"New Name","gender":"male"}}' | pancake.sh customers-update PAGE_ID CUSTOMER_ID
  customers-update)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    customer_id="${2:?CUSTOMER_ID required}"
    body="$(cat)"
    pancake_request_page PUT "/api/public_api/v1/pages/${page_id}/page_customers/${customer_id}" "$body"
    ;;

  # Add a note to a customer
  # Usage: echo '{"message":"Customer prefers morning calls"}' | pancake.sh customers-add-note PAGE_ID CUSTOMER_ID
  customers-add-note)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    customer_id="${2:?CUSTOMER_ID required}"
    body="$(cat)"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/page_customers/${customer_id}/notes" "$body"
    ;;

  # Update a customer note
  # Usage: echo '{"note_id":"abc123","message":"Updated note"}' | pancake.sh customers-update-note PAGE_ID CUSTOMER_ID
  customers-update-note)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    customer_id="${2:?CUSTOMER_ID required}"
    body="$(cat)"
    pancake_request_page PUT "/api/public_api/v1/pages/${page_id}/page_customers/${customer_id}/notes" "$body"
    ;;

  # Delete a customer note
  # Usage: echo '{"note_id":"abc123"}' | pancake.sh customers-delete-note PAGE_ID CUSTOMER_ID
  customers-delete-note)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    customer_id="${2:?CUSTOMER_ID required}"
    body="$(cat)"
    pancake_request_page DELETE "/api/public_api/v1/pages/${page_id}/page_customers/${customer_id}/notes" "$body"
    ;;

  # ==========================================================================
  # STATISTICS
  # ==========================================================================

  # Get ads campaign statistics
  # Usage: pancake.sh stats-campaigns PAGE_ID SINCE UNTIL
  stats-campaigns)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/pages_campaigns?since=${since}&until=${until}"
    ;;

  # Get ads statistics
  # Usage: pancake.sh stats-ads PAGE_ID SINCE UNTIL TYPE
  # TYPE: by_id or by_time
  stats-ads)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    type="${4:?TYPE required (by_id or by_time)}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/ads?since=${since}&until=${until}&type=${type}"
    ;;

  # Get customer engagement statistics
  # Usage: pancake.sh stats-engagement PAGE_ID DATE_RANGE [BY_HOUR] [USER_IDS]
  # DATE_RANGE format: "27/07/2021 00:00:00 - 26/08/2021 23:59:59"
  stats-engagement)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    date_range="${2:?DATE_RANGE required}"
    by_hour="${3:-false}"
    user_ids="${4:-}"
    encoded_date_range=$(url_encode "$date_range")
    qs="date_range=${encoded_date_range}&by_hour=${by_hour}"
    if [[ -n "$user_ids" ]]; then
      qs="${qs}&user_ids=${user_ids}"
    fi
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/customer_engagements?${qs}"
    ;;

  # Get page statistics
  # Usage: pancake.sh stats-page PAGE_ID SINCE UNTIL
  stats-page)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/pages?since=${since}&until=${until}"
    ;;

  # Get tag statistics
  # Usage: pancake.sh stats-tags PAGE_ID SINCE UNTIL
  stats-tags)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/tags?since=${since}&until=${until}"
    ;;

  # Get user/staff statistics
  # Usage: pancake.sh stats-users PAGE_ID DATE_RANGE
  stats-users)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    date_range="${2:?DATE_RANGE required}"
    encoded_date_range=$(url_encode "$date_range")
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/statistics/users?date_range=${encoded_date_range}"
    ;;

  # Get new customer statistics
  # Usage: pancake.sh stats-new-customers PAGE_ID DATE_RANGE [GROUP_BY]
  # GROUP_BY: day, hour, page_id
  stats-new-customers)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    date_range="${2:?DATE_RANGE required}"
    group_by="${3:-day}"
    encoded_date_range=$(url_encode "$date_range")
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/page_customers?date_range=${encoded_date_range}&group_by=${group_by}"
    ;;

  # ==========================================================================
  # TAGS
  # ==========================================================================

  # List all tags for a page
  # Usage: pancake.sh tags-list PAGE_ID
  tags-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/tags"
    ;;

  # ==========================================================================
  # POSTS
  # ==========================================================================

  # List posts for a page
  # Usage: pancake.sh posts-list PAGE_ID SINCE UNTIL PAGE_NUMBER PAGE_SIZE [TYPE]
  # TYPE: video, photo, text, livestream
  posts-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    page_number="${4:?PAGE_NUMBER required}"
    page_size="${5:?PAGE_SIZE required}"
    type="${6:-}"
    qs="since=${since}&until=${until}&page_number=${page_number}&page_size=${page_size}"
    if [[ -n "$type" ]]; then
      qs="${qs}&type=${type}"
    fi
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/posts?${qs}"
    ;;

  # ==========================================================================
  # USERS (Staff)
  # ==========================================================================

  # List users/staff for a page
  # Usage: pancake.sh users-list PAGE_ID
  users-list)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/users"
    ;;

  # Update round robin users
  # Usage: echo '{"inbox":["user1"],"comment":["user2"]}' | pancake.sh users-round-robin PAGE_ID
  users-round-robin)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    body="$(cat)"
    pancake_request_page POST "/api/public_api/v1/pages/${page_id}/round_robin_users" "$body"
    ;;

  # ==========================================================================
  # CALL LOGS
  # ==========================================================================

  # Get SIP call logs
  # Usage: pancake.sh call-logs PAGE_ID SIP_ID PAGE_NUMBER PAGE_SIZE [SINCE] [UNTIL]
  call-logs)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    sip_id="${2:?SIP_ID required}"
    page_number="${3:?PAGE_NUMBER required}"
    page_size="${4:?PAGE_SIZE required}"
    since="${5:-}"
    until="${6:-}"
    qs="id=${sip_id}&page_number=${page_number}&page_size=${page_size}"
    if [[ -n "$since" ]]; then
      qs="${qs}&since=${since}"
    fi
    if [[ -n "$until" ]]; then
      qs="${qs}&until=${until}"
    fi
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/sip_call_logs?${qs}"
    ;;

  # ==========================================================================
  # EXPORT DATA
  # ==========================================================================

  # Export conversations from ads
  # Usage: pancake.sh export-ads-conversations PAGE_ID SINCE UNTIL [OFFSET]
  export-ads-conversations)
    require_env PAGE_ACCESS_TOKEN
    page_id="${1:?PAGE_ID required}"
    since="${2:?SINCE timestamp required}"
    until="${3:?UNTIL timestamp required}"
    offset="${4:-0}"
    pancake_request_page GET "/api/public_api/v1/pages/${page_id}/export_data?action=conversations_from_ads&since=${since}&until=${until}&offset=${offset}"
    ;;

  # ==========================================================================
  # UPLOAD CONTENT
  # ==========================================================================

  # Upload media content to a page
  # Usage: pancake.sh upload PAGE_ID FILE_PATH
  upload)
    confirm_write
    page_id="${1:?PAGE_ID required}"
    file_path="${2:?FILE_PATH required}"
    pancake_upload "$page_id" "$file_path"
    ;;

  # ==========================================================================
  # CHAT PLUGIN
  # ==========================================================================

  # Send message via chat plugin
  # Usage: echo '{"message":"Hello!","from_id":"web_xxx",...}' | pancake.sh chat-plugin-send PAGE_ID
  chat-plugin-send)
    page_id="${1:?PAGE_ID required}"
    body="$(cat)"
    curl -s -X POST -H "Content-Type: application/json" -d "$body" "${PANCAKE_BASE_URL}/api/v1/pke_chat_plugin/messages?page_id=${page_id}"
    ;;

  # Get chat plugin messages
  # Usage: pancake.sh chat-plugin-messages PAGE_ID CONVERSATION_ID [OFFSET]
  chat-plugin-messages)
    page_id="${1:?PAGE_ID required}"
    conversation_id="${2:?CONVERSATION_ID required}"
    offset="${3:-0}"
    curl -s -X GET "${PANCAKE_BASE_URL}/api/v1/pke_chat_plugin/messages?page_id=${page_id}&conversation_id=${conversation_id}&offset=${offset}"
    ;;

  # ==========================================================================
  # HELP
  # ==========================================================================

  help|--help|-h|"")
    cat <<'HELP'
Pancake API Script

Usage: bash scripts/pancake.sh <command> [args...]

PAGES:
  pages-list                                    List all pages
  pages-generate-token PAGE_ID                  Generate page access token

CONVERSATIONS:
  conversations-list PAGE_ID [QUERY]            List conversations
  conversations-tag PAGE_ID CONV_ID             Add/remove tag (stdin: JSON)
  conversations-assign PAGE_ID CONV_ID          Assign staff (stdin: JSON)
  conversations-read PAGE_ID CONV_ID            Mark as read
  conversations-unread PAGE_ID CONV_ID          Mark as unread

MESSAGES:
  messages-list PAGE_ID CONV_ID [COUNT]         Get messages
  messages-send PAGE_ID CONV_ID                 Send message (stdin: JSON)

CUSTOMERS:
  customers-list PAGE_ID SINCE UNTIL PAGE [SIZE] [ORDER]
  customers-update PAGE_ID CUST_ID              Update customer (stdin: JSON)
  customers-add-note PAGE_ID CUST_ID            Add note (stdin: JSON)
  customers-update-note PAGE_ID CUST_ID         Update note (stdin: JSON)
  customers-delete-note PAGE_ID CUST_ID         Delete note (stdin: JSON)

STATISTICS:
  stats-campaigns PAGE_ID SINCE UNTIL           Ads campaign stats
  stats-ads PAGE_ID SINCE UNTIL TYPE            Ads stats (by_id/by_time)
  stats-engagement PAGE_ID DATE_RANGE [BY_HOUR] Engagement stats
  stats-page PAGE_ID SINCE UNTIL                Page stats
  stats-tags PAGE_ID SINCE UNTIL                Tag stats
  stats-users PAGE_ID DATE_RANGE                User stats
  stats-new-customers PAGE_ID DATE_RANGE [GROUP]

TAGS:
  tags-list PAGE_ID                             List all tags

POSTS:
  posts-list PAGE_ID SINCE UNTIL PAGE SIZE [TYPE]

USERS:
  users-list PAGE_ID                            List staff
  users-round-robin PAGE_ID                     Update round robin (stdin: JSON)

OTHER:
  call-logs PAGE_ID SIP_ID PAGE SIZE [SINCE] [UNTIL]
  export-ads-conversations PAGE_ID SINCE UNTIL [OFFSET]
  upload PAGE_ID FILE_PATH                      Upload media
  chat-plugin-send PAGE_ID                      Send chat plugin msg (stdin: JSON)
  chat-plugin-messages PAGE_ID CONV_ID [OFFSET]

Environment Variables:
  PAGE_ACCESS_TOKEN   Required for page-scoped endpoints
  USER_ACCESS_TOKEN   Required for user-scoped endpoints
  CONFIRM_WRITE=YES   Required for write operations
  PANCAKE_BASE_URL    Override base URL (default: https://pages.fm)
HELP
    ;;

  *)
    echo "Unknown command: $cmd" >&2
    echo "Run 'bash scripts/pancake.sh help' for usage information." >&2
    exit 1
    ;;
esac
```

