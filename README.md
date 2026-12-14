# Dailymotion API

[English](#english) · [中文](#中文)

## English

This repo reads public Dailymotion data with Python or curl. You can search videos by keyword and read a video's details, a channel's profile, and the channel's videos. You need one EveryInfra API key. You do not need a Dailymotion account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Dailymotion API has 6 capabilities, all listed on the platform page: <https://everyinfra.com/en/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/dailymotion-api.git
cd dailymotion-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search football --out videos.csv
python main.py video "<video url>" --out video.json
python main.py channel https://www.dailymotion.com/euronews-en
python main.py channel-videos https://www.dailymotion.com/euronews-en --out channel_videos.csv
```

- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"dailymotion","action":"search","params":{"keyword":"football"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `video`, `channel`, and `channel_videos` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `video` | $1.39 |
| `channel` | $1.39 |
| `channel_videos` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_pricing>
- Prices for the other 2 Dailymotion capabilities are on the platform page: <https://everyinfra.com/en/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `is_live` | Whether the item is live content. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `channel_id` | Channel ID. |
| `channel_name` | Channel name. |
| `channel_url` | Channel link. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned). |

All parameters and fields: <https://everyinfra.com/en/dailymotion-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_fields_search>

#### `video` (video details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `tags` | Array of tags. |
| `is_live` | Whether the item is live content. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `channel_id` | Channel ID. |
| `channel_name` | Channel name. |
| `channel_url` | Channel link. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned). |

All parameters and fields: <https://everyinfra.com/en/dailymotion-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_fields_video>

#### `channel` (channel)

| Field | Meaning |
|---|---|
| `channel_id` | Channel ID. |
| `username` | Username (@handle). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `display_name` | Display name; can differ from username. |
| `description` | Summary or description, usually shorter than text. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `video_count` | Number of videos: for channel, the total videos in the channel; for playlist, the videos in that playlist. |
| `recent_videos` | Recently published videos, each with its title, link, view count, duration and so on; absent when there are none. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/dailymotion-api/channel?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_fields_channel>

#### `channel_videos` (channel videos)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `tags` | Array of tags. |
| `is_live` | Whether the item is live content. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `channel_id` | Channel ID. |
| `channel_name` | Channel name. |
| `channel_url` | Channel link. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned). |

All parameters and fields: <https://everyinfra.com/en/dailymotion-api/channel_videos?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_fields_channel_videos>

### FAQ

**Do I need a Dailymotion account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_faq>

**Can I connect the Dailymotion API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_faq>.

**What legal points apply when I use Dailymotion data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Dailymotion data can I get?**

The EveryInfra Dailymotion API has 6 capabilities:

- keyword search
- video details
- comments
- channel
- channel videos
- playlist

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search football --out videos.csv` | 2026-11-29 19:30 | 10 | $0.001389 |
| `python main.py video "<video url>" --out video.json` | 2026-11-29 19:30 | 1 | $0.001389 |
| `python main.py channel https://www.dailymotion.com/euronews-en` | 2026-11-29 19:31 | 1 | $0.001389 |
| `python main.py channel-videos https://www.dailymotion.com/euronews-en --out channel_videos.csv` | 2026-11-29 19:31 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Dailymotion 公开数据：按关键词搜视频，读视频详情、频道资料和频道视频。只需一把 EveryInfra API Key，不用 Dailymotion 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Dailymotion 共 6 个能力：<https://everyinfra.com/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/dailymotion-api.git
cd dailymotion-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search football --out videos.csv
python main.py video "<视频链接>" --out video.json
python main.py channel https://www.dailymotion.com/euronews-en
python main.py channel-videos https://www.dailymotion.com/euronews-en --out channel_videos.csv
```

- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"dailymotion","action":"search","params":{"keyword":"football"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`video`、`channel`、`channel_videos` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 视频详情 | `video` | $1.39 |
| 频道资料 | `channel` | $1.39 |
| 频道视频 | `channel_videos` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_pricing>
- Dailymotion 其他 2 个能力的单价见平台页 <https://everyinfra.com/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `duration_seconds` | 时长，单位秒。 |
| `is_live` | 是否为直播内容。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `channel_id` | 频道 ID。 |
| `channel_name` | 频道名。 |
| `channel_url` | 频道链接。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）。 |

完整参数和字段：<https://everyinfra.com/dailymotion-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_fields_search>

#### `video`（视频详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `duration_seconds` | 时长，单位秒。 |
| `view_count` | 浏览/播放数。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `tags` | 标签数组。 |
| `is_live` | 是否为直播内容。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `channel_id` | 频道 ID。 |
| `channel_name` | 频道名。 |
| `channel_url` | 频道链接。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）。 |

完整参数和字段：<https://everyinfra.com/dailymotion-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_fields_video>

#### `channel`（频道资料）

| 字段 | 含义 |
|---|---|
| `channel_id` | 频道 ID。 |
| `username` | 用户名（@handle）。 |
| `name` | 名称。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `description` | 简介或描述，通常比 text 短。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `follower_count` | 粉丝数。 |
| `video_count` | 视频数：channel 是频道视频总数，playlist 是该播放列表里的视频数。 |
| `recent_videos` | 最近发布的视频列表，每项是一个视频（标题、链接、播放数、时长等）；没有时不出现这个字段。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/dailymotion-api/channel?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_fields_channel>

#### `channel_videos`（频道视频）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `duration_seconds` | 时长，单位秒。 |
| `view_count` | 浏览/播放数。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `tags` | 标签数组。 |
| `is_live` | 是否为直播内容。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `channel_id` | 频道 ID。 |
| `channel_name` | 频道名。 |
| `channel_url` | 频道链接。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）。 |

完整参数和字段：<https://everyinfra.com/dailymotion-api/channel_videos?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_fields_channel_videos>

### 常见问题

**调用时要不要提供 Dailymotion 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_faq>

**能把 Dailymotion 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_faq>。

**用 Dailymotion 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Dailymotion 的哪些数据？**

Dailymotion 有 6 个能力：关键词搜索、视频详情、评论、频道资料、频道视频、播放列表。每个能力的参数和返回字段见平台页 <https://everyinfra.com/dailymotion-api?utm_source=github&utm_medium=example_repo&utm_campaign=dailymotion-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search football --out videos.csv` | 2026-11-29 19:30 | 10 | $0.001389 |
| `python main.py video "<视频链接>" --out video.json` | 2026-11-29 19:30 | 1 | $0.001389 |
| `python main.py channel https://www.dailymotion.com/euronews-en` | 2026-11-29 19:31 | 1 | $0.001389 |
| `python main.py channel-videos https://www.dailymotion.com/euronews-en --out channel_videos.csv` | 2026-11-29 19:31 | 20 | $0.001389 |

`video` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "xby5bsu",
  "title": "Attack! Wild Football! - Full Episodes",
  "description": "Attack! Wild Football! Completed Movie <br />#Short Drama #S…",
  "duration_seconds": 6688,
  "view_count": 15,
  "like_count": 0,
  "comment_count": 0,
  "category": "FUN",
  "tags": [
    "#short",
    "#fullmovie",
    "#englishsub"
  ],
  "duration_sec": 6688
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
