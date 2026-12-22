---
name: youtube-analytics
description: "YouTube Data API v3 analytics toolkit. Analyze YouTube channels, videos, and search results. Use when the user asks to: check YouTube channel stats, analyze video performance, compare channels, search for videos, get subscriber counts, view engagement metrics, find trending videos, get channel uploads, or analyze YouTube competition. Requires a YouTube Data API v3 key from Google Cloud Console."
---

# YouTube Analytics Toolkit

## Setup

Install dependencies:

```bash
cd scripts && npm install
```

Configure credentials by creating a `.env` file in the project root:

```
YOUTUBE_API_KEY=AIzaSy...your-api-key
YOUTUBE_DEFAULT_MAX_RESULTS=50
```

**Prerequisites**: A Google Cloud project with the YouTube Data API v3 enabled. Get your API key from the [Google Cloud Console](https://console.cloud.google.com/apis/credentials).

## Quick Start

| User says | Function to call |
|-----------|-----------------|
| "Analyze this YouTube channel" | `analyzeChannel(channelId)` |
| "Compare these two channels" | `compareChannels([id1, id2])` |
| "How is this video performing?" | `analyzeVideo(videoId)` |
| "Search YouTube for [topic]" | `searchAndAnalyze(query)` |
| "Get stats for this channel" | `getChannelStats(channelId)` |
| "Get this video's view count" | `getVideoStats(videoId)` |
| "Find channels about [topic]" | `searchChannels(query)` |
| "Show recent uploads from this channel" | `getChannelVideos(channelId)` |

Execute functions by importing from `scripts/src/index.ts`:

```typescript
import { analyzeChannel, searchAndAnalyze } from './scripts/src/index.js';

const analysis = await analyzeChannel('UCxxxxxxxx');
```

Or run directly with tsx:

```bash
npx tsx scripts/src/index.ts
```

## Workflow Pattern

Every analysis follows three phases:

### 1. Analyze
Run API functions. Each call hits the YouTube Data API and returns structured data.

### 2. Auto-Save
All results automatically save as JSON files to `results/{category}/`. File naming patterns:
- Named results: `{sanitized_name}.json`
- Auto-generated: `YYYYMMDD_HHMMSS__{operation}.json`

### 3. Summarize
After analysis, read the saved JSON files and create a markdown summary in `results/summaries/` with data tables, comparisons, and insights.

## High-Level Functions

| Function | Purpose | What it gathers |
|----------|---------|----------------|
| `analyzeChannel(channelId)` | Full channel analysis | Channel info, recent videos, avg views per video |
| `compareChannels(channelIds)` | Compare multiple channels | Side-by-side subscribers, views, video counts |
| `analyzeVideo(videoId)` | Video performance analysis | Views, likes, comments, like rate, comment rate |
| `searchAndAnalyze(query, maxResults?)` | Search + stats | Search results with full video statistics |

## Individual API Functions

For granular control, import specific functions from the API modules. See [references/api-reference.md](references/api-reference.md) for the complete list of 13 API functions with parameters, types, and examples.

### Channel Functions

| Function | Purpose |
|----------|---------|
| `getChannel(channelId)` | Get full channel details |
| `getChannelStats(channelId)` | Get simplified stats (subscribers, views, videoCount) |
| `getMultipleChannels(channelIds)` | Batch fetch multiple channels |

### Video Functions

| Function | Purpose |
|----------|---------|
| `getVideo(videoId)` | Get full video details |
| `getVideoStats(videoId)` | Get simplified stats (views, likes, comments) |
| `getMultipleVideos(videoIds)` | Batch fetch multiple videos |
| `getChannelVideos(channelId)` | Get recent uploads from a channel |

### Search Functions

| Function | Purpose |
|----------|---------|
| `searchVideos(query, options?)` | Search for videos |
| `searchChannels(query, options?)` | Search for channels |

## Results Storage

Results auto-save to `results/` with this structure:

```
results/
├── channels/       # Channel data and comparisons
├── videos/         # Video data and analyses
├── search/         # Search results
└── summaries/      # Human-readable markdown summaries
```

### Managing Results

```typescript
import { listResults, loadResult, getLatestResult } from './scripts/src/index.js';

// List recent results
const files = listResults('channels', 10);

// Load a specific result
const data = loadResult(files[0]);

// Get most recent result for an operation
const latest = getLatestResult('channels', 'channel_analysis');
```

## Tips

1. **Use channel IDs** — Channel IDs start with `UC` (e.g., `UCxxxxxxxx`). You can find them in the channel URL or page source.
2. **Request summaries** — After pulling data, ask for a markdown summary with tables and insights.
3. **Compare channels** — Use `compareChannels()` to benchmark competitors side by side.
4. **Batch requests** — Use `getMultipleChannels()` or `getMultipleVideos()` for efficient batch lookups.
5. **Search + analyze** — `searchAndAnalyze()` combines search with full video stats in one call.

## [Additional Markdown]

### references/api-reference.md

# API Reference

Complete function reference for all YouTube Analytics Toolkit modules.

## Table of Contents

- [Channel API](#channel-api) (3 functions)
- [Video API](#video-api) (4 functions)
- [Search API](#search-api) (2 functions)
- [Orchestration](#orchestration) (4 functions)
- [Storage](#storage) (4 functions)

---

## Channel API

Import: `from './api/channels.js'`

### `getChannel(channelId, options?)`

Get full channel details by ID.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelId` | `string` | required | YouTube channel ID (starts with UC) |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<ChannelResponse>` — `{id, title, description, customUrl?, publishedAt, country?, thumbnails?, statistics: {viewCount, subscriberCount, videoCount}, uploadsPlaylistId?}`

### `getChannelStats(channelId)`

Get simplified channel statistics as numbers.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelId` | `string` | required | YouTube channel ID |

**Returns:** `Promise<ChannelStats>` — `{subscribers: number, views: number, videoCount: number}`

### `getMultipleChannels(channelIds, options?)`

Get multiple channels in a single API call.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelIds` | `string[]` | required | Array of channel IDs |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<ChannelResponse[]>`

---

## Video API

Import: `from './api/videos.js'`

### `getVideo(videoId, options?)`

Get full video details by ID.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `videoId` | `string` | required | YouTube video ID |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<VideoResponse>` — `{id, title, description, publishedAt, channelId, channelTitle, tags?, thumbnails?, statistics: {viewCount, likeCount, commentCount}, duration?}`

### `getVideoStats(videoId)`

Get simplified video statistics as numbers.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `videoId` | `string` | required | YouTube video ID |

**Returns:** `Promise<VideoStats>` — `{views: number, likes: number, comments: number}`

### `getMultipleVideos(videoIds, options?)`

Get multiple videos in a single API call.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `videoIds` | `string[]` | required | Array of video IDs |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<VideoResponse[]>`

### `getChannelVideos(channelId, options?)`

Get videos from a channel's uploads playlist.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelId` | `string` | required | YouTube channel ID |
| `options.maxResults` | `number` | `50` | Maximum videos to return |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<VideoResponse[]>` — Array of full video details from the channel's recent uploads.

---

## Search API

Import: `from './api/search.js'`

### `searchVideos(query, options?)`

Search YouTube for videos.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `string` | required | Search query string |
| `options.maxResults` | `number` | `50` | Maximum results |
| `options.publishedAfter` | `string` | `undefined` | ISO date filter (e.g., `"2024-01-01T00:00:00Z"`) |
| `options.publishedBefore` | `string` | `undefined` | ISO date filter |
| `options.order` | `string` | `"relevance"` | Sort order: `date`, `rating`, `relevance`, `title`, `videoCount`, `viewCount` |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<SearchResponse>` — `{items: [{id: {kind, videoId?, channelId?}, snippet: {title, description, publishedAt, channelId, channelTitle, thumbnails?}}], pageInfo?, nextPageToken?, prevPageToken?}`

### `searchChannels(query, options?)`

Search YouTube for channels.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `string` | required | Search query string |
| `options.maxResults` | `number` | `50` | Maximum results |
| `options.order` | `string` | `"relevance"` | Sort order: `date`, `rating`, `relevance`, `title`, `videoCount`, `viewCount` |
| `options.save` | `boolean` | `true` | Save results to JSON |

**Returns:** `Promise<SearchResponse>`

---

## Orchestration

Import: `from './index.js'`

### `analyzeChannel(channelId)`

Comprehensive channel analysis — fetches channel info, recent videos, and calculates average views per video.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelId` | `string` | required | YouTube channel ID |

**Returns:** `Promise<ChannelAnalysis>` — `{channel: ChannelResponse, recentVideos: VideoResponse[], stats: {subscribers, totalViews, videoCount, avgViewsPerVideo}}`

### `compareChannels(channelIds)`

Compare multiple YouTube channels side by side. Returns channels sorted by subscriber count.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `channelIds` | `string[]` | required | Array of channel IDs to compare |

**Returns:** `Promise<{channels: [{id, title, subscribers, views, videoCount, viewsPerVideo}], summary: {totalChannels, totalSubscribers, totalViews, topBySubscribers}}>`

### `analyzeVideo(videoId)`

Analyze a single video's performance with engagement metrics.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `videoId` | `string` | required | YouTube video ID |

**Returns:** `Promise<VideoAnalysis>` — `{video: VideoResponse, engagement: {views, likes, comments, likeRate, commentRate}}`

### `searchAndAnalyze(query, maxResults?)`

Search for videos and get full statistics for each result.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `string` | required | Search query |
| `maxResults` | `number` | `10` | Number of results |

**Returns:** `Promise<{query, videos: [{id, title, channelTitle, views, likes, comments, publishedAt}]}>`

---

## Storage

Import: `from './core/storage.js'`

### `saveResult<T>(data, category, operation, name?)`

Save result data to a JSON file with metadata wrapper.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `data` | `T` | required | Data to save |
| `category` | `string` | required | Category directory (e.g., `"channels"`, `"videos"`) |
| `operation` | `string` | required | Operation name (e.g., `"channel_analysis"`) |
| `name` | `string` | `undefined` | Optional name for filename |

**Returns:** `string` — Full path to the saved file.

### `loadResult<T>(filepath)`

Load a previously saved result from a JSON file.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `filepath` | `string` | required | Path to the JSON file |

**Returns:** `SavedResult<T> | null`

### `listResults(category, limit?)`

List saved result files for a category, sorted newest first.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `category` | `string` | required | Category to list |
| `limit` | `number` | `undefined` | Max results to return |

**Returns:** `string[]` — Array of file paths.

### `getLatestResult<T>(category, operation?)`

Get the most recent result for a category, optionally filtered by operation.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `category` | `string` | required | Category to search |
| `operation` | `string` | `undefined` | Filter by operation name |

**Returns:** `SavedResult<T> | null`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adamkristopher",
  "slug": "youtube-analytics",
  "displayName": "YouTube Analytics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769465352916,
    "commit": "https://github.com/clawdbot/skills/commit/90a0401db686aea56a11863bee13ed1407cba75e"
  },
  "history": []
}
```

### scripts/package.json

```json
{
  "name": "youtube-toolkit",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "dotenv": "^16.4.7",
    "googleapis": "^170.0.0",
    "tsx": "^4.19.2",
    "typescript": "^5.7.2"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/setup.sh

```shell
#!/bin/bash
cd "$(dirname "$0")" && npm install
```

### scripts/src/api/channels.ts

```typescript
/**
 * Channels API - YouTube channel data retrieval
 */

import { getClient } from '../core/client.js';
import { saveResult } from '../core/storage.js';

/**
 * Channel options
 */
export interface ChannelOptions {
  save?: boolean;
}

/**
 * Channel response with normalized data
 */
export interface ChannelResponse {
  id: string;
  title: string;
  description: string;
  customUrl?: string;
  publishedAt: string;
  country?: string;
  thumbnails?: {
    default?: { url: string };
    medium?: { url: string };
    high?: { url: string };
  };
  statistics: {
    viewCount: string;
    subscriberCount: string;
    videoCount: string;
  };
  uploadsPlaylistId?: string;
}

/**
 * Simplified channel statistics
 */
export interface ChannelStats {
  subscribers: number;
  views: number;
  videoCount: number;
}

/**
 * Get channel by ID
 *
 * @param channelId - YouTube channel ID (starts with UC)
 * @param options - Optional settings
 * @returns Channel data
 */
export async function getChannel(channelId: string, options: ChannelOptions = {}): Promise<ChannelResponse> {
  const { save = true } = options;

  const client = getClient();

  const response = await client.channels.list({
    id: [channelId],
    part: ['snippet', 'statistics', 'contentDetails'],
  });

  const item = response.data.items?.[0];
  if (!item) {
    throw new Error(`Channel not found: ${channelId}`);
  }

  const result: ChannelResponse = {
    id: item.id || channelId,
    title: item.snippet?.title || '',
    description: item.snippet?.description || '',
    customUrl: item.snippet?.customUrl,
    publishedAt: item.snippet?.publishedAt || '',
    country: item.snippet?.country,
    thumbnails: item.snippet?.thumbnails as ChannelResponse['thumbnails'],
    statistics: {
      viewCount: item.statistics?.viewCount || '0',
      subscriberCount: item.statistics?.subscriberCount || '0',
      videoCount: item.statistics?.videoCount || '0',
    },
    uploadsPlaylistId: item.contentDetails?.relatedPlaylists?.uploads,
  };

  if (save) {
    saveResult(result, 'channels', 'channel', channelId);
  }

  return result;
}

/**
 * Get simplified channel statistics
 *
 * @param channelId - YouTube channel ID
 * @returns Simplified stats with numbers
 */
export async function getChannelStats(channelId: string): Promise<ChannelStats> {
  const channel = await getChannel(channelId, { save: false });

  return {
    subscribers: parseInt(channel.statistics.subscriberCount, 10),
    views: parseInt(channel.statistics.viewCount, 10),
    videoCount: parseInt(channel.statistics.videoCount, 10),
  };
}

/**
 * Get multiple channels in a single API call
 *
 * @param channelIds - Array of channel IDs
 * @param options - Optional settings
 * @returns Array of channel data
 */
export async function getMultipleChannels(channelIds: string[], options: ChannelOptions = {}): Promise<ChannelResponse[]> {
  const { save = true } = options;

  const client = getClient();

  const response = await client.channels.list({
    id: channelIds,
    part: ['snippet', 'statistics', 'contentDetails'],
  });

  const results: ChannelResponse[] = (response.data.items || []).map(item => ({
    id: item.id || '',
    title: item.snippet?.title || '',
    description: item.snippet?.description || '',
    customUrl: item.snippet?.customUrl,
    publishedAt: item.snippet?.publishedAt || '',
    country: item.snippet?.country,
    thumbnails: item.snippet?.thumbnails as ChannelResponse['thumbnails'],
    statistics: {
      viewCount: item.statistics?.viewCount || '0',
      subscriberCount: item.statistics?.subscriberCount || '0',
      videoCount: item.statistics?.videoCount || '0',
    },
    uploadsPlaylistId: item.contentDetails?.relatedPlaylists?.uploads,
  }));

  if (save) {
    saveResult(results, 'channels', 'multiple_channels');
  }

  return results;
}
```

### scripts/src/api/search.ts

```typescript
/**
 * Search API - YouTube search functionality
 */

import { getClient } from '../core/client.js';
import { saveResult } from '../core/storage.js';
import { getSettings } from '../config/settings.js';

/**
 * Search options
 */
export interface SearchOptions {
  maxResults?: number;
  publishedAfter?: string;
  publishedBefore?: string;
  order?: 'date' | 'rating' | 'relevance' | 'title' | 'videoCount' | 'viewCount';
  save?: boolean;
}

/**
 * Search result item
 */
export interface SearchResultItem {
  id: {
    kind: string;
    videoId?: string;
    channelId?: string;
    playlistId?: string;
  };
  snippet: {
    title: string;
    description: string;
    publishedAt: string;
    channelId: string;
    channelTitle: string;
    thumbnails?: {
      default?: { url: string };
      medium?: { url: string };
      high?: { url: string };
    };
  };
}

/**
 * Search response
 */
export interface SearchResponse {
  items: SearchResultItem[];
  pageInfo?: {
    totalResults: number;
    resultsPerPage: number;
  };
  nextPageToken?: string;
  prevPageToken?: string;
}

/**
 * Search for videos
 *
 * @param query - Search query string
 * @param options - Optional settings
 * @returns Search results
 */
export async function searchVideos(query: string, options: SearchOptions = {}): Promise<SearchResponse> {
  const settings = getSettings();
  const {
    maxResults = settings.defaultMaxResults,
    publishedAfter,
    publishedBefore,
    order = 'relevance',
    save = true,
  } = options;

  const client = getClient();

  const response = await client.search.list({
    q: query,
    type: ['video'],
    part: ['snippet'],
    maxResults,
    order,
    ...(publishedAfter && { publishedAfter }),
    ...(publishedBefore && { publishedBefore }),
  });

  const result: SearchResponse = {
    items: (response.data.items || []).map(item => ({
      id: {
        kind: item.id?.kind || '',
        videoId: item.id?.videoId,
        channelId: item.id?.channelId,
        playlistId: item.id?.playlistId,
      },
      snippet: {
        title: item.snippet?.title || '',
        description: item.snippet?.description || '',
        publishedAt: item.snippet?.publishedAt || '',
        channelId: item.snippet?.channelId || '',
        channelTitle: item.snippet?.channelTitle || '',
        thumbnails: item.snippet?.thumbnails as SearchResultItem['snippet']['thumbnails'],
      },
    })),
    pageInfo: response.data.pageInfo as SearchResponse['pageInfo'],
    nextPageToken: response.data.nextPageToken || undefined,
    prevPageToken: response.data.prevPageToken || undefined,
  };

  if (save) {
    const sanitizedQuery = query.replace(/[^a-zA-Z0-9]/g, '_').substring(0, 30);
    saveResult(result, 'search', 'videos', sanitizedQuery);
  }

  return result;
}

/**
 * Search for channels
 *
 * @param query - Search query string
 * @param options - Optional settings
 * @returns Search results
 */
export async function searchChannels(query: string, options: SearchOptions = {}): Promise<SearchResponse> {
  const settings = getSettings();
  const {
    maxResults = settings.defaultMaxResults,
    order = 'relevance',
    save = true,
  } = options;

  const client = getClient();

  const response = await client.search.list({
    q: query,
    type: ['channel'],
    part: ['snippet'],
    maxResults,
    order,
  });

  const result: SearchResponse = {
    items: (response.data.items || []).map(item => ({
      id: {
        kind: item.id?.kind || '',
        videoId: item.id?.videoId,
        channelId: item.id?.channelId,
        playlistId: item.id?.playlistId,
      },
      snippet: {
        title: item.snippet?.title || '',
        description: item.snippet?.description || '',
        publishedAt: item.snippet?.publishedAt || '',
        channelId: item.snippet?.channelId || '',
        channelTitle: item.snippet?.channelTitle || '',
        thumbnails: item.snippet?.thumbnails as SearchResultItem['snippet']['thumbnails'],
      },
    })),
    pageInfo: response.data.pageInfo as SearchResponse['pageInfo'],
    nextPageToken: response.data.nextPageToken || undefined,
    prevPageToken: response.data.prevPageToken || undefined,
  };

  if (save) {
    const sanitizedQuery = query.replace(/[^a-zA-Z0-9]/g, '_').substring(0, 30);
    saveResult(result, 'search', 'channels', sanitizedQuery);
  }

  return result;
}
```

### scripts/src/api/videos.ts

```typescript
/**
 * Videos API - YouTube video data retrieval
 */

import { getClient } from '../core/client.js';
import { saveResult } from '../core/storage.js';
import { getChannel } from './channels.js';

/**
 * Video options
 */
export interface VideoOptions {
  save?: boolean;
}

/**
 * Channel videos options
 */
export interface ChannelVideosOptions {
  maxResults?: number;
  save?: boolean;
}

/**
 * Video response with normalized data
 */
export interface VideoResponse {
  id: string;
  title: string;
  description: string;
  publishedAt: string;
  channelId: string;
  channelTitle: string;
  tags?: string[];
  thumbnails?: {
    default?: { url: string };
    medium?: { url: string };
    high?: { url: string };
  };
  statistics: {
    viewCount: string;
    likeCount: string;
    commentCount: string;
  };
  duration?: string;
}

/**
 * Simplified video statistics
 */
export interface VideoStats {
  views: number;
  likes: number;
  comments: number;
}

/**
 * Get video by ID
 *
 * @param videoId - YouTube video ID
 * @param options - Optional settings
 * @returns Video data
 */
export async function getVideo(videoId: string, options: VideoOptions = {}): Promise<VideoResponse> {
  const { save = true } = options;

  const client = getClient();

  const response = await client.videos.list({
    id: [videoId],
    part: ['snippet', 'statistics', 'contentDetails'],
  });

  const item = response.data.items?.[0];
  if (!item) {
    throw new Error(`Video not found: ${videoId}`);
  }

  const result: VideoResponse = {
    id: item.id || videoId,
    title: item.snippet?.title || '',
    description: item.snippet?.description || '',
    publishedAt: item.snippet?.publishedAt || '',
    channelId: item.snippet?.channelId || '',
    channelTitle: item.snippet?.channelTitle || '',
    tags: item.snippet?.tags,
    thumbnails: item.snippet?.thumbnails as VideoResponse['thumbnails'],
    statistics: {
      viewCount: item.statistics?.viewCount || '0',
      likeCount: item.statistics?.likeCount || '0',
      commentCount: item.statistics?.commentCount || '0',
    },
    duration: item.contentDetails?.duration,
  };

  if (save) {
    saveResult(result, 'videos', 'video', videoId);
  }

  return result;
}

/**
 * Get simplified video statistics
 *
 * @param videoId - YouTube video ID
 * @returns Simplified stats with numbers
 */
export async function getVideoStats(videoId: string): Promise<VideoStats> {
  const video = await getVideo(videoId, { save: false });

  return {
    views: parseInt(video.statistics.viewCount, 10),
    likes: parseInt(video.statistics.likeCount, 10),
    comments: parseInt(video.statistics.commentCount, 10),
  };
}

/**
 * Get multiple videos in a single API call
 *
 * @param videoIds - Array of video IDs
 * @param options - Optional settings
 * @returns Array of video data
 */
export async function getMultipleVideos(videoIds: string[], options: VideoOptions = {}): Promise<VideoResponse[]> {
  const { save = true } = options;

  const client = getClient();

  const response = await client.videos.list({
    id: videoIds,
    part: ['snippet', 'statistics', 'contentDetails'],
  });

  const results: VideoResponse[] = (response.data.items || []).map(item => ({
    id: item.id || '',
    title: item.snippet?.title || '',
    description: item.snippet?.description || '',
    publishedAt: item.snippet?.publishedAt || '',
    channelId: item.snippet?.channelId || '',
    channelTitle: item.snippet?.channelTitle || '',
    tags: item.snippet?.tags,
    thumbnails: item.snippet?.thumbnails as VideoResponse['thumbnails'],
    statistics: {
      viewCount: item.statistics?.viewCount || '0',
      likeCount: item.statistics?.likeCount || '0',
      commentCount: item.statistics?.commentCount || '0',
    },
    duration: item.contentDetails?.duration,
  }));

  if (save) {
    saveResult(results, 'videos', 'multiple_videos');
  }

  return results;
}

/**
 * Get videos from a channel's uploads playlist
 *
 * @param channelId - YouTube channel ID
 * @param options - Optional settings including maxResults
 * @returns Array of video data
 */
export async function getChannelVideos(channelId: string, options: ChannelVideosOptions = {}): Promise<VideoResponse[]> {
  const { maxResults = 50, save = true } = options;

  const client = getClient();

  // First, get the channel's uploads playlist ID
  const channel = await getChannel(channelId, { save: false });
  const uploadsPlaylistId = channel.uploadsPlaylistId;

  if (!uploadsPlaylistId) {
    throw new Error(`Could not find uploads playlist for channel: ${channelId}`);
  }

  // Get playlist items
  const playlistResponse = await client.playlistItems.list({
    playlistId: uploadsPlaylistId,
    part: ['snippet'],
    maxResults,
  });

  // Extract video IDs
  const videoIds = (playlistResponse.data.items || [])
    .map(item => item.snippet?.resourceId?.videoId)
    .filter((id): id is string => !!id);

  if (videoIds.length === 0) {
    return [];
  }

  // Get full video details
  const videos = await getMultipleVideos(videoIds, { save: false });

  if (save) {
    saveResult(videos, 'videos', 'channel_videos', channelId);
  }

  return videos;
}
```

### scripts/src/config/settings.ts

```typescript
/**
 * Settings Module - Environment configuration for YouTube Data API v3
 */

import { config } from 'dotenv';
import { join } from 'path';

// Load .env file from current working directory
config();

/**
 * Settings interface for YouTube API configuration
 */
export interface Settings {
  /** YouTube Data API v3 key */
  apiKey: string;
  /** Default max results for list queries */
  defaultMaxResults: number;
  /** Directory path for storing results */
  resultsDir: string;
}

/**
 * Validation result from validateSettings()
 */
export interface ValidationResult {
  valid: boolean;
  errors: string[];
}

/**
 * Get current settings from environment variables
 */
export function getSettings(): Settings {
  return {
    apiKey: process.env.YOUTUBE_API_KEY || '',
    defaultMaxResults: parseInt(process.env.YOUTUBE_DEFAULT_MAX_RESULTS || '50', 10),
    resultsDir: join(process.cwd(), 'results'),
  };
}

/**
 * Validate that all required settings are present
 */
export function validateSettings(): ValidationResult {
  const settings = getSettings();
  const errors: string[] = [];

  if (!settings.apiKey) {
    errors.push('YOUTUBE_API_KEY is required');
  }

  return {
    valid: errors.length === 0,
    errors,
  };
}
```

### scripts/src/core/client.ts

```typescript
/**
 * YouTube API Client - Singleton wrapper for YouTube Data API v3
 */

import { google, youtube_v3 } from 'googleapis';
import { getSettings, validateSettings } from '../config/settings.js';

// Singleton client instance
let clientInstance: youtube_v3.Youtube | null = null;

/**
 * Get the YouTube Data API v3 client (singleton)
 *
 * @returns The YouTube client instance
 * @throws Error if credentials are invalid
 */
export function getClient(): youtube_v3.Youtube {
  if (clientInstance) {
    return clientInstance;
  }

  const validation = validateSettings();
  if (!validation.valid) {
    throw new Error(`Invalid YouTube credentials: ${validation.errors.join(', ')}`);
  }

  const settings = getSettings();

  clientInstance = google.youtube({
    version: 'v3',
    auth: settings.apiKey,
  });

  return clientInstance;
}

/**
 * Get the YouTube API key from settings
 *
 * @returns API key string
 */
export function getApiKey(): string {
  const settings = getSettings();
  return settings.apiKey;
}

/**
 * Reset the client singleton (useful for testing)
 */
export function resetClient(): void {
  clientInstance = null;
}
```

### scripts/src/core/storage.ts

```typescript
/**
 * Storage Module - Auto-save results to JSON files with metadata
 */

import { existsSync, mkdirSync, writeFileSync, readFileSync, readdirSync } from 'fs';
import { join } from 'path';
import { getSettings } from '../config/settings.js';

/**
 * Metadata wrapper for saved results
 */
export interface ResultMetadata {
  savedAt: string;
  category: string;
  operation: string;
  name?: string;
}

/**
 * Wrapped result with metadata
 */
export interface SavedResult<T = unknown> {
  metadata: ResultMetadata;
  data: T;
}

/**
 * Generate timestamp string for filenames: YYYYMMDD_HHMMSS
 */
function getTimestamp(): string {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  const hours = String(now.getHours()).padStart(2, '0');
  const minutes = String(now.getMinutes()).padStart(2, '0');
  const seconds = String(now.getSeconds()).padStart(2, '0');
  return `${year}${month}${day}_${hours}${minutes}${seconds}`;
}

/**
 * Sanitize string for use in filename
 */
function sanitizeFilename(str: string): string {
  return str.replace(/[^a-zA-Z0-9_-]/g, '_').toLowerCase();
}

/**
 * Save result data to a JSON file with metadata wrapper
 *
 * @param data - The data to save
 * @param category - Category directory (e.g., 'channels', 'videos', 'search')
 * @param operation - Operation name (e.g., 'channel_analysis', 'video_stats')
 * @param name - Name for the file (e.g., channel name, video title)
 * @returns The full path to the saved file
 */
export function saveResult<T>(
  data: T,
  category: string,
  operation: string,
  name?: string
): string {
  const settings = getSettings();
  const categoryDir = join(settings.resultsDir, category);

  // Ensure category directory exists
  if (!existsSync(categoryDir)) {
    mkdirSync(categoryDir, { recursive: true });
  }

  // Build filename - use name if provided, otherwise operation with timestamp
  let filename: string;
  if (name) {
    const sanitizedName = sanitizeFilename(name).substring(0, 50);
    filename = `${sanitizedName}.json`;
  } else {
    const timestamp = getTimestamp();
    const sanitizedOperation = sanitizeFilename(operation);
    filename = `${timestamp}__${sanitizedOperation}.json`;
  }
  const filepath = join(categoryDir, filename);

  // Build wrapped result
  const result: SavedResult<T> = {
    metadata: {
      savedAt: new Date().toISOString(),
      category,
      operation,
      ...(name && { name }),
    },
    data,
  };

  // Write to file
  writeFileSync(filepath, JSON.stringify(result, null, 2), 'utf-8');

  return filepath;
}

/**
 * Load a saved result from a JSON file
 *
 * @param filepath - Path to the JSON file
 * @returns The parsed result or null if file doesn't exist
 */
export function loadResult<T = unknown>(filepath: string): SavedResult<T> | null {
  if (!existsSync(filepath)) {
    return null;
  }

  try {
    const content = readFileSync(filepath, 'utf-8');
    return JSON.parse(content) as SavedResult<T>;
  } catch {
    return null;
  }
}

/**
 * List saved result files for a category
 *
 * @param category - Category to list results for
 * @param limit - Maximum number of results to return
 * @returns Array of file paths, sorted by date descending (newest first)
 */
export function listResults(category: string, limit?: number): string[] {
  const settings = getSettings();
  const categoryDir = join(settings.resultsDir, category);

  if (!existsSync(categoryDir)) {
    return [];
  }

  const files = readdirSync(categoryDir)
    .filter(f => f.endsWith('.json'))
    .map(f => join(categoryDir, f))
    .sort((a, b) => {
      // Sort by filename (which starts with timestamp) descending
      const nameA = a.split('/').pop() || '';
      const nameB = b.split('/').pop() || '';
      return nameB.localeCompare(nameA);
    });

  if (limit !== undefined) {
    return files.slice(0, limit);
  }

  return files;
}

/**
 * Get the most recent result for a category/operation
 *
 * @param category - Category to search
 * @param operation - Optional operation to filter by
 * @returns The most recent result or null
 */
export function getLatestResult<T = unknown>(
  category: string,
  operation?: string
): SavedResult<T> | null {
  let files = listResults(category);

  if (operation) {
    const sanitized = sanitizeFilename(operation);
    files = files.filter(f => f.includes(`__${sanitized}`));
  }

  if (files.length === 0) {
    return null;
  }

  return loadResult<T>(files[0]);
}
```

### scripts/src/index.ts

```typescript
/**
 * YouTube Analytics Toolkit - Main Entry Point
 *
 * Simple interface for YouTube Data API v3 analysis.
 * All results are automatically saved to the /results directory with timestamps.
 *
 * Usage:
 *   import { getChannelStats, searchVideos } from './index.js';
 *   const stats = await getChannelStats('UCxxxxxxxx');
 */

// Re-export all API functions
export * from './api/channels.js';
export * from './api/videos.js';
export * from './api/search.js';

// Re-export core utilities
export { getClient, getApiKey, resetClient } from './core/client.js';
export { saveResult, loadResult, listResults, getLatestResult } from './core/storage.js';
export { getSettings, validateSettings } from './config/settings.js';

// Import for orchestration functions
import { getChannel, getChannelStats, getMultipleChannels } from './api/channels.js';
import { getVideo, getVideoStats, getMultipleVideos, getChannelVideos } from './api/videos.js';
import { searchVideos } from './api/search.js';
import { saveResult } from './core/storage.js';

// ============================================================================
// HIGH-LEVEL ORCHESTRATION FUNCTIONS
// ============================================================================

/**
 * Channel analysis result
 */
export interface ChannelAnalysis {
  channel: Awaited<ReturnType<typeof getChannel>>;
  recentVideos: Awaited<ReturnType<typeof getChannelVideos>>;
  stats: {
    subscribers: number;
    totalViews: number;
    videoCount: number;
    avgViewsPerVideo: number;
  };
}

/**
 * Comprehensive channel analysis - get channel info, recent videos, and calculated stats
 *
 * @param channelId - YouTube channel ID
 * @returns Channel data with recent videos and calculated metrics
 */
export async function analyzeChannel(channelId: string): Promise<ChannelAnalysis> {
  console.log('\n📺 Analyzing channel...');

  console.log('  → Getting channel info...');
  const channel = await getChannel(channelId, { save: false });

  console.log('  → Getting recent videos...');
  const recentVideos = await getChannelVideos(channelId, { maxResults: 50, save: false });

  // Calculate average views
  const totalVideoViews = recentVideos.reduce((sum, v) => sum + parseInt(v.statistics.viewCount, 10), 0);
  const avgViewsPerVideo = recentVideos.length > 0 ? Math.round(totalVideoViews / recentVideos.length) : 0;

  const result: ChannelAnalysis = {
    channel,
    recentVideos,
    stats: {
      subscribers: parseInt(channel.statistics.subscriberCount, 10),
      totalViews: parseInt(channel.statistics.viewCount, 10),
      videoCount: parseInt(channel.statistics.videoCount, 10),
      avgViewsPerVideo,
    },
  };

  // Save with channel name as filename
  saveResult(result, 'channels', 'channel_analysis', channel.title);

  console.log('✅ Channel analysis complete\n');
  return result;
}

/**
 * Compare multiple YouTube channels
 *
 * @param channelIds - Array of channel IDs to compare
 * @returns Comparison data for all channels
 */
export async function compareChannels(channelIds: string[]) {
  console.log(`\n📊 Comparing ${channelIds.length} channels...`);

  const channels = await getMultipleChannels(channelIds, { save: false });

  const comparison = channels.map(ch => ({
    id: ch.id,
    title: ch.title,
    subscribers: parseInt(ch.statistics.subscriberCount, 10),
    views: parseInt(ch.statistics.viewCount, 10),
    videoCount: parseInt(ch.statistics.videoCount, 10),
    viewsPerVideo: parseInt(ch.statistics.videoCount, 10) > 0
      ? Math.round(parseInt(ch.statistics.viewCount, 10) / parseInt(ch.statistics.videoCount, 10))
      : 0,
  }));

  // Sort by subscribers descending
  comparison.sort((a, b) => b.subscribers - a.subscribers);

  const result = {
    channels: comparison,
    summary: {
      totalChannels: comparison.length,
      totalSubscribers: comparison.reduce((sum, c) => sum + c.subscribers, 0),
      totalViews: comparison.reduce((sum, c) => sum + c.views, 0),
      topBySubscribers: comparison[0]?.title || 'N/A',
    },
  };

  saveResult(result, 'channels', 'channel_comparison');

  console.log('✅ Channel comparison complete\n');
  return result;
}

/**
 * Video analysis result
 */
export interface VideoAnalysis {
  video: Awaited<ReturnType<typeof getVideo>>;
  engagement: {
    views: number;
    likes: number;
    comments: number;
    likeRate: number;
    commentRate: number;
  };
}

/**
 * Analyze a single video's performance
 *
 * @param videoId - YouTube video ID
 * @returns Video data with engagement metrics
 */
export async function analyzeVideo(videoId: string): Promise<VideoAnalysis> {
  console.log('\n🎬 Analyzing video...');

  const video = await getVideo(videoId, { save: false });

  const views = parseInt(video.statistics.viewCount, 10);
  const likes = parseInt(video.statistics.likeCount, 10);
  const comments = parseInt(video.statistics.commentCount, 10);

  const result: VideoAnalysis = {
    video,
    engagement: {
      views,
      likes,
      comments,
      likeRate: views > 0 ? parseFloat(((likes / views) * 100).toFixed(2)) : 0,
      commentRate: views > 0 ? parseFloat(((comments / views) * 100).toFixed(4)) : 0,
    },
  };

  // Save with video title as filename
  saveResult(result, 'videos', 'video_analysis', video.title);

  console.log('✅ Video analysis complete\n');
  return result;
}

/**
 * Search and analyze top videos for a keyword
 *
 * @param query - Search query
 * @param maxResults - Number of results (default 10)
 * @returns Search results with video stats
 */
export async function searchAndAnalyze(query: string, maxResults = 10) {
  console.log(`\n🔍 Searching for "${query}"...`);

  console.log('  → Searching videos...');
  const searchResults = await searchVideos(query, { maxResults, save: false });

  const videoIds = searchResults.items
    .filter(item => item.id.videoId)
    .map(item => item.id.videoId as string);

  if (videoIds.length === 0) {
    return { query, videos: [] };
  }

  console.log(`  → Getting stats for ${videoIds.length} videos...`);
  const videos = await getMultipleVideos(videoIds, { save: false });

  const result = {
    query,
    videos: videos.map(v => ({
      id: v.id,
      title: v.title,
      channelTitle: v.channelTitle,
      views: parseInt(v.statistics.viewCount, 10),
      likes: parseInt(v.statistics.likeCount, 10),
      comments: parseInt(v.statistics.commentCount, 10),
      publishedAt: v.publishedAt,
    })),
  };

  const sanitizedQuery = query.replace(/[^a-zA-Z0-9]/g, '_').substring(0, 30);
  saveResult(result, 'search', 'search_analysis', sanitizedQuery);

  console.log('✅ Search analysis complete\n');
  return result;
}

// Print help when run directly
if (process.argv[1] === new URL(import.meta.url).pathname) {
  console.log(`
YouTube Analytics Toolkit
=========================

Channel functions:
  - getChannel(channelId)              Get channel details
  - getChannelStats(channelId)         Get simplified stats (subscribers, views, videoCount)
  - getMultipleChannels(channelIds)    Get multiple channels at once
  - analyzeChannel(channelId)          Full channel analysis with recent videos
  - compareChannels(channelIds)        Compare multiple channels

Video functions:
  - getVideo(videoId)                  Get video details
  - getVideoStats(videoId)             Get simplified stats (views, likes, comments)
  - getMultipleVideos(videoIds)        Get multiple videos at once
  - getChannelVideos(channelId)        Get videos from a channel
  - analyzeVideo(videoId)              Full video analysis with engagement metrics

Search functions:
  - searchVideos(query, options?)      Search for videos
  - searchChannels(query, options?)    Search for channels
  - searchAndAnalyze(query)            Search and get full stats

All results are automatically saved to /results directory.
`);
}
```

### scripts/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "tests"]
}
```

