---
name: download-anything
description: >
  Find and download virtually any digital resource from the internet — ebooks, academic papers,
  movies, TV shows, music, software, images, fonts, courses, and more. Covers both English and
  Chinese internet ecosystems. Includes CLI tool workflows (yt-dlp, aria2, gallery-dl, spotdl),
  resource site directories, cloud drive search engines (百度/阿里/夸克网盘搜索), and search
  techniques (Google dorks). Use when the user wants to: (1) download a video, audio, or media
  from a URL, (2) find and download an ebook or academic paper, (3) find and download software,
  (4) search for any digital resource, (5) batch download images or media from a gallery/site,
  (6) download torrents or magnet links, (7) find free stock assets (images, video, audio, fonts),
  (8) search Chinese cloud drives for resources, or (9) any task involving finding or downloading
  digital content from the internet.
---

# Download Anything

Find it. Download it. Any resource, any format.

## Toolkit

```bash
# Install all tools at once
bash scripts/install-toolkit.sh
```

| Tool | Install | Purpose |
|------|---------|---------|
| `yt-dlp` | `brew install yt-dlp` | Video/audio from 1800+ sites |
| `aria2c` | `brew install aria2` | Multi-thread downloads, torrents |
| `gallery-dl` | `pip3 install gallery-dl` | Batch image/media, 170+ sites |
| `spotdl` | `pip3 install spotdl` | Spotify playlists → local files |
| `wget` | `brew install wget` | Recursive downloads, site mirroring |
| `curl` | pre-installed | HTTP requests, API calls |
| `ffmpeg` | `brew install ffmpeg` | Media conversion |
| `jq` | `brew install jq` | JSON parsing for automation |

## Decision Tree

| Want to download... | Tool / Approach |
|---------------------|----------------|
| YouTube / social media video | `scripts/dl-video.sh URL` (auto-detects Bilibili cookies) |
| Audio from any video URL | `scripts/dl-audio.sh URL` |
| Spotify playlist/album/track | `spotdl URL` |
| Images from gallery/artist page | `scripts/dl-gallery.sh URL` |
| A direct file URL (fast) | `scripts/dl-file.sh URL` (aria2, 16 connections) |
| A torrent or magnet link | `scripts/dl-torrent.sh "magnet:..."` |
| Subtitles for a video | `scripts/dl-subtitle.sh QUERY` |
| An ebook or paper | → [references/ebooks.md](references/ebooks.md) |
| A movie or TV show | → [references/video.md](references/video.md) |
| Music / game soundtracks / OST | → [references/music.md](references/music.md) |
| Software or app | → [references/software.md](references/software.md) |
| Stock images/video/audio/fonts | → [references/media-assets.md](references/media-assets.md) |
| Chinese cloud drive resources | → [references/cloud-search.md](references/cloud-search.md) |
| Online courses | → [references/education.md](references/education.md) |
| Something else / not sure | → [references/search-techniques.md](references/search-techniques.md) |

## Scripts

All in `scripts/`. Each does one thing. Compose as needed.

| Script | What it does | Key args |
|--------|-------------|----------|
| `install-toolkit.sh` | Install all CLI tools | — |
| `dl-video.sh URL [QUALITY]` | Download video (auto cookies for Bilibili) | `best`/`1080`/`720`/`480` |
| `dl-audio.sh URL [FORMAT]` | Extract audio | `mp3`/`opus`/`flac`/`best` |
| `dl-file.sh URL [OUTPUT]` | Fast multi-thread download | 16 connections via aria2 |
| `dl-gallery.sh URL [DIR] [ARGS...]` | Batch download images | extra args passed to gallery-dl |
| `dl-torrent.sh MAGNET [DIR]` | Download torrent/magnet | via aria2 |
| `dl-subtitle.sh QUERY [LANG]` | Search & download subtitles | `en`/`zh`/`ja` etc. |

## Quick One-Liners

```bash
# Best quality video
yt-dlp -f "bv*+ba/b" "URL"

# 1080p video + subtitles
yt-dlp -f "bv[height<=1080]+ba/b" --write-subs --sub-langs "en,zh" "URL"

# Extract audio as MP3
yt-dlp -x --audio-format mp3 "URL"

# Download YouTube playlist
yt-dlp --yes-playlist "URL"

# Fast file download (16 connections)
aria2c -x16 -s16 -k1M "URL"

# Download magnet
aria2c --seed-time=0 "magnet:?xt=..."

# Batch images from gallery
gallery-dl "URL"

# Spotify album → local MP3s
spotdl "SPOTIFY_URL"

# All PDFs from a page
wget -r -l1 -A "*.pdf" "URL"

# Video metadata as JSON (automation)
yt-dlp -j "URL"

# Get direct URL without downloading
yt-dlp -g "URL"
```

## Agent Automation Patterns

**Video pipeline:** `yt-dlp -j URL` → parse JSON → select format → `yt-dlp -f FORMAT URL -o OUTPUT`

**Ebook search:** Search Anna's Archive / Z-Library / 鸠摩搜书 → get download page → extract link → `aria2c`

**Bulk media:** `gallery-dl --dump-json URL` → review items → `gallery-dl -d OUTPUT URL`

**Music:** `spotdl SPOTIFY_URL` (auto YouTube match + metadata) or `yt-dlp -x --audio-format mp3 YOUTUBE_URL`

## Domain Instability

Many resource sites rotate domains. When a URL fails:
1. Search: `[site name] mirror 2026` or `[站名] 最新地址`
2. Check Reddit/Twitter for community mirror lists
3. Anna's Archive = most resilient ebook meta-search
4. For Chinese cloud search: check 网盘之家导航 for latest links

## References

| File | Content |
|------|---------|
| [ebooks.md](references/ebooks.md) | Ebook sites, academic papers, audiobooks, manga, Chinese books |
| [video.md](references/video.md) | Torrent sites, DDL, subtitles, anime, Chinese video |
| [music.md](references/music.md) | Free music, download tools, Chinese music, podcasts |
| [software.md](references/software.md) | Software archives, package managers, Chinese sites |
| [media-assets.md](references/media-assets.md) | Stock images, video, audio, fonts |
| [cloud-search.md](references/cloud-search.md) | Chinese cloud drive search (百度/阿里/夸克) |
| [education.md](references/education.md) | Free courses and MOOCs |
| [tools-reference.md](references/tools-reference.md) | Detailed CLI syntax and advanced flags |
| [search-techniques.md](references/search-techniques.md) | Google dorks, search strategies |

## [Additional Markdown]

### references/cloud-search.md

# Cloud Drive Search (网盘搜索)

**This is critical infrastructure for Chinese internet users.** Resources are shared via cloud drives (Baidu Pan, Alibaba Cloud Drive, Quark, etc.), and specialized search engines index these shared links. This is the Chinese equivalent of torrent sites for the English internet.

---

## Domain Warning

Cloud drive search engine domains change frequently due to takedowns. If any URL below is dead:

1. Search `[站名] 最新地址` or `[站名] 新域名` on Baidu/Google
2. Check 网盘之家导航 (aggregator) for updated links
3. Search on Weibo or V2EX for community-shared current URLs

---

## Multi-Platform Aggregators

Search across Baidu Pan, Alibaba Cloud Drive, Quark, Xunlei, and more in one place.

| Name | URL | Platforms Covered | Notes |
|------|-----|-------------------|-------|
| **网盘之家导航** | wowenda.com | Links to many search engines | **Start here.** Navigation hub. Updated links to individual search engines. |
| **兄弟盘** | (search for current domain) | 7+ platforms (Ali, Quark, Xunlei, Baidu, etc.) | One of the most comprehensive. Multi-platform in one search. |
| **优聚搜** | v4.jujuso.com | Multiple platforms | Simple, fast. Clean results. (Previously ujuso.com, migrated 2025.) |
| **UP云搜** | upyunso.com | Alibaba Cloud Drive focus | Clean. No forced registration. |
| **1号线报** | (search for current domain) | 6+ platforms | Regular updates. Clean interface. |

## Alibaba Cloud Drive Search (阿里云盘搜索)

Alibaba Cloud Drive (阿里云盘) has become the dominant sharing platform due to fast speeds without VIP requirements.

| Name | URL | Notes |
|------|-----|-------|
| **猫狸盘搜** | alipansou.com | Most popular Ali pan search. Large index. No mandatory registration. |

## Baidu Pan Search (百度网盘搜索)

Baidu Pan is the oldest and most established, but free download speeds are severely throttled. VIP recommended.

| Name | URL | Notes |
|------|-----|-------|
| **学霸盘** | (search for current domain) | Academic/learning resources focus. Good for textbooks and course materials. |
| **小白盘** | (search for current domain) | Long-running. Simple interface. |

**Baidu Pan speed workaround:** Use aria2 with browser cookie export to bypass speed throttling on free accounts.

## Resource Navigation Sites (资源导航)

Curated link collections covering hundreds of resource sites, organized by category.

| Name | URL | What | Notes |
|------|-----|------|-------|
| **图欧学习资源导航** | tuostudy.upnb.top | Learning resources, AI tools, cloud drive links, software | **Excellent starting point.** Hundreds of curated links. Free, public. |
| **学吧导航** | xue8nav.com | Learning resources across 10+ categories | 400K+ users. Android app available. Covers programming, design, languages. |

## How to Use Cloud Drive Search (Workflow)

1. **Search** on an aggregator (优聚搜, 猫狸盘搜, etc.) using the resource name
2. **Click** the result link -- it will redirect to the cloud drive sharing page
3. **Save** to your own cloud drive (click "保存到网盘")
4. **Download** from your cloud drive app, or use a download manager

### For Agent Automation

Cloud drive search is browser-dependent (CAPTCHA, link verification). Agent role is:
- Help user identify the right search engine for their needs
- Provide the search URL with query embedded
- Guide through the save-and-download workflow
- Suggest alternative search engines if one is down

## Cloud Drive Comparison

| Platform | Free Space | Free Speed | Sharing | Notes |
|----------|-----------|------------|---------|-------|
| **阿里云盘** | 100GB+ | Fast | Active community | Best overall for sharing. No speed throttle on free tier. |
| **百度网盘** | 5GB (free) | Heavily throttled | Largest legacy library | Most content historically, but speed is terrible without VIP (~100KB/s). |
| **夸克网盘** | 10GB | Fast | Growing | By Alibaba. Clean UI. Growing content. |
| **迅雷云盘** | 6GB | Fast | Some | Built-in P2P acceleration. |
| **123云盘** | 2TB | Fast | Growing | Generous free space. |

## Tips

- **Alibaba Cloud Drive is the current best** for Chinese resource sharing. Most new shares go here.
- **Baidu Pan is legacy** -- huge catalog of older resources, but terrible free-tier speeds. Only use if the resource isn't on Ali.
- **"阿里云盘" + resource name** on Google/Baidu is a quick search shortcut.
- **Sharing links expire.** If a link is dead, search again -- someone usually re-shares popular resources.
- **For academic resources** (textbooks, papers, courses), 学霸盘 and 图欧导航 are the best entry points.
- **For entertainment** (movies, TV, music), 猫狸盘搜 and 优聚搜 have the broadest coverage.

### references/ebooks.md

# Ebooks, Academic Papers & Comics

## Table of Contents
- [Shadow Libraries](#shadow-libraries)
- [Public Domain / Legal Ebooks](#public-domain--legal-ebooks)
- [Academic Papers](#academic-papers)
- [Audiobooks](#audiobooks)
- [Manga & Comics](#manga--comics)
- [Chinese Ebooks](#chinese-ebooks)
- [Download Tips](#download-tips)

---

## Shadow Libraries

Domains change frequently. If a URL is dead, search `[site name] mirror 2026` or check Anna's Archive.

| Name | URL | Scale | Format | Notes |
|------|-----|-------|--------|-------|
| **Anna's Archive** | annas-archive.li / .gl / .in | 61M+ books, 95M+ papers | All | Unified search across LibGen + Sci-Hub + Z-Lib. Check current domain -- .org/.se/.pm suspended. |
| **Z-Library** | z-lib.id / z-library.sk | 10M books, 85M articles | All | Registration required. Daily download limits (5-10/day free). |
| **Library Genesis (LibGen)** | libgen.li / libgen.rs / libgen.st | Millions | PDF/EPUB/DJVU | Oldest shadow library. Multiple mirrors. Some domains time out -- try alternates. |

## Public Domain / Legal Ebooks

| Name | URL | Scale | Format | Notes |
|------|-----|-------|--------|-------|
| **Project Gutenberg** | gutenberg.org | 70,000+ | EPUB/Kindle/HTML/TXT | Public domain only. No registration. Oldest digital library. |
| **Standard Ebooks** | standardebooks.org | 900+ | EPUB/Kindle/EPUB3 | Beautifully typeset public domain books. Curated, high-quality formatting. |
| **Open Library** | openlibrary.org | Millions | EPUB/PDF (borrow) | Internet Archive lending library. Free account required. 14-day borrow, 1 book at a time. |
| **Internet Archive Books** | archive.org/details/texts | 20M+ | PDF/EPUB/DJVU | Massive collection. Includes scanned books, magazines, government docs. |
| **ManyBooks** | manybooks.net | 50,000+ | EPUB/Kindle/PDF | Aggregates public domain + indie authors. Clean interface. |

## Academic Papers

| Name | URL | Scale | Access | Notes |
|------|-----|-------|--------|-------|
| **Sci-Hub** | sci-hub.se / .st / .ru | 85M+ papers | Paste DOI or URL | Corpus frozen ~2022, no new papers after that. Domain rotates. |
| **arXiv** | arxiv.org | 2.4M+ | Free, legal | Preprints: physics, math, CS, bio, econ. No paywall. PDF direct download. |
| **CORE** | core.ac.uk | 402M+ | Free, legal | Aggregates open access papers from repositories worldwide. API available. |
| **Semantic Scholar** | semanticscholar.org | 200M+ | Free, legal | AI-powered academic search. PDF links when available. API for batch queries. |
| **PubMed Central** | pmc.ncbi.nlm.nih.gov | 8M+ | Free, legal | Biomedical/life sciences full-text archive. Free access mandated by NIH. |
| **Unpaywall** | unpaywall.org | 30M+ OA articles | Browser extension | Finds legal open-access versions of paywalled papers. Also has API. |
| **Google Scholar** | scholar.google.com | Index only | Search | Often links to free PDFs. Use `filetype:pdf` in Google for direct hits. |
| **Connected Papers** | connectedpapers.com | Visual exploration | Search | Builds visual graph of related papers. Great for literature review. |

## Audiobooks

| Name | URL | What | Notes |
|------|-----|------|-------|
| **LibriVox** | librivox.org | 20,000+ free public domain audiobooks | Volunteer-read. Quality varies. MP3/OGG. Free, no account needed. |
| **AudioBook Bay (ABB)** | audiobookbay.lu (check current) | Audiobook torrents | Requires torrent client. Domain changes. Large catalog. |
| **Libby** | libbyapp.com | Library ebook/audiobook lending | Requires library card. Borrow for free. OverDrive-powered. |
| **Internet Archive Audio** | archive.org/details/audio | Audiobooks + live music + radio | Public domain audiobooks section. Free. |
| **Loyal Books** | loyalbooks.com | 7,000+ free audiobooks | Public domain. MP3 + podcast feed. |

## Manga & Comics

| Name | URL | What | Notes |
|------|-----|------|-------|
| **MangaDex** | mangadex.org | Community-driven manga | Multi-language. Fan translations. Free, no ads. API available. |
| **MANGA Plus** | mangaplus.shueisha.co.jp | Official Shueisha manga | Legal. Free first/latest chapters. Simulpub with Japan. |
| **GetComics** | getcomics.org | DC/Marvel/indie comics | DDL links. Western comics focus. |
| **ComicExtra** | comicextra.me (check current) | Online comic reading | Web reader. Domain changes. |
| **Nyaa** | nyaa.si | Manga scanlation torrents | Under "Literature" category. Japanese/English. |

## Chinese Ebooks

| Name | URL | What | Notes |
|------|-----|------|-------|
| **鸠摩搜书** | jiumodiary.com | Aggregated ebook search engine | Searches multiple sources. Direct download links. Best starting point for Chinese ebooks. |
| **熊猫搜书** | xmsoushu.com (check current) | Ebook search aggregator | Similar to 鸠摩. Domain may change. |
| **书格** | www.shuge.org | Chinese classical texts / ancient books | Scanned originals. High-quality digitization. Free. |
| **书伴** | bookfere.com | Kindle resources + ebook tools | Calibre guides, format conversion tips, ebook sources list. |
| **Z-Library** | z-lib.id | Chinese books too | Has significant Chinese-language collection. Same limits as English. |

## Download Tips

- **Format priority for ebooks:** EPUB > AZW3/MOBI (Kindle) > PDF. EPUB reflows; PDF doesn't.
- **Calibre** (`brew install --cask calibre`) converts between all ebook formats.
- **DOI to PDF pipeline:** Have DOI? Try `sci-hub.se/DOI` first. If blocked, search DOI on Semantic Scholar or CORE for open-access version.
- **For textbooks:** Check Anna's Archive first (largest index), then LibGen, then Z-Library.
- **Chinese academic papers:** CNKI (cnki.net) is paywalled but many universities provide access. Try searching the paper title on Google Scholar for free versions.

### references/education.md

# Educational Resources

## Table of Contents
- [Major MOOC Platforms](#major-mooc-platforms)
- [Specialized Learning](#specialized-learning)
- [Chinese Platforms](#chinese-platforms)
- [Bilibili Education](#bilibili-education)
- [Downloadable Course Materials](#downloadable-course-materials)
- [Tips](#tips)

---

## Major MOOC Platforms

| Name | URL | Cost | What | Notes |
|------|-----|------|------|-------|
| **MIT OpenCourseWare** | ocw.mit.edu | Free | Thousands of MIT courses: syllabi, lecture notes, videos, exams | Gold standard. No login required. Full video lectures. Truly free. |
| **Khan Academy** | khanacademy.org | Free | K-12 through college. Math, science, computing, arts, economics | 100% free. No ads. Interactive exercises. Self-paced. |
| **Coursera** | coursera.org | Audit free | University courses from top institutions | Free to audit (videos + readings). Certificate costs $49-99. Financial aid available. |
| **edX** | edx.org | Audit free | MIT, Harvard, etc. Similar to Coursera | Free audit access to most courses. Now owned by 2U. |
| **freeCodeCamp** | freecodecamp.org | Free | Full-stack web dev, data science, ML | Project-based. Free certifications. Active community. **Best free coding education.** |
| **Open Yale Courses** | oyc.yale.edu | Free | Yale course lectures and materials | Smaller catalog but high quality. |
| **Stanford Online** | online.stanford.edu | Varies | Stanford courses, some free | Check for free options. |
| **The Odin Project** | theodinproject.com | Free | Full-stack web development curriculum | Project-based. Ruby/JS paths. Community-driven. |

## Specialized Learning

| Name | URL | Focus | Notes |
|------|-----|-------|-------|
| **Codecademy** | codecademy.com | Coding | Interactive. Free tier available. Pro for more content. |
| **LeetCode** | leetcode.com | Algorithm practice | Free tier with most problems. Good for interview prep. |
| **3Blue1Brown** | 3blue1brown.com / YouTube | Math visualization | Beautiful math explainers. Free on YouTube. |
| **Crash Course** | YouTube: CrashCourse | Multi-subject | Short, engaging video courses on dozens of subjects. |
| **OpenStax** | openstax.org | Free textbooks | Peer-reviewed textbooks. PDF/web. College-level. Rice University. |
| **LibreTexts** | libretexts.org | Free textbooks | Open textbooks for STEM. Collaborative editing. |

## Chinese Platforms

| Name | URL | What | Notes |
|------|-----|------|-------|
| **学堂在线** | xuetangx.com | Chinese MOOC by Tsinghua University | Leading Chinese MOOC platform. Thousands of courses. Free to audit. |
| **中国大学MOOC** | icourse163.org | NetEase + Ministry of Education | Largest Chinese MOOC. Free certificates for some courses. |
| **网易公开课** | open.163.com | Translated international courses + originals | TED talks, Yale/MIT courses with Chinese subtitles. Free. |
| **慕课网 (imooc)** | imooc.com | Programming / IT courses | Free + paid tiers. Practical, project-oriented. |

## Bilibili Education

Bilibili (bilibili.com) is not a course platform, but its education ecosystem is massive and free.

**How to find courses:**
- Search `[topic] 教程` (tutorial) or `[topic] 课程` (course)
- Many university professors upload full course series
- Community quality control via danmaku (bullet comments) and ratings

**Popular education categories on Bilibili:**
- Programming / CS: `Python教程`, `前端开发`, `机器学习`
- Math: `高等数学`, `线性代数`, `概率论`
- Language: `英语学习`, `日语入门`
- Science: `物理`, `化学`, `生物`
- Design: `PS教程`, `UI设计`, `视频剪辑`

**Download Bilibili courses:**
```bash
# yt-dlp supports Bilibili
yt-dlp "https://www.bilibili.com/video/BV..."

# For members-only content, use cookies
yt-dlp --cookies-from-browser chrome "URL"

# Download entire multi-part video (合集)
yt-dlp --yes-playlist "URL"

# List all parts first
yt-dlp --flat-playlist "URL"
```

## Downloadable Course Materials

Many platforms allow downloading materials for offline use:

| Platform | Downloadable Content | How |
|----------|---------------------|-----|
| **MIT OCW** | Lecture notes, problem sets, exams (PDF). Some video. | Direct download from course page. |
| **Khan Academy** | Videos (via yt-dlp) | `yt-dlp "khanacademy.org/..."` |
| **Coursera** | Videos, slides (enrolled courses) | Use `coursera-dl` (`pip install coursera-dl`) or yt-dlp with cookies. |
| **edX** | Videos, transcripts (enrolled) | `edx-dl` tool or yt-dlp. |
| **freeCodeCamp** | All curriculum is web-based | Use `wget --mirror` for offline copy. |
| **OpenStax** | Full textbooks as PDF | Direct download from site. |

## Tips

- **Audit vs Enroll:** On Coursera/edX, "audit" = free (videos + readings, no cert). "Enroll" = paid (cert + graded assignments). Always audit first.
- **Coursera financial aid** is available and fairly easy to get -- just write a short paragraph explaining why.
- **For Chinese learners:** Bilibili is often better than formal MOOC platforms for practical skills. More engaging, more community feedback.
- **Offline viewing:** yt-dlp works on Coursera, edX, Khan Academy, Bilibili, YouTube -- all major education platforms.
- **Cloud drive resources:** Many Chinese users share complete course packages on Alibaba Cloud Drive. Search on 猫狸盘搜 or 优聚搜 (see `cloud-search.md`).

### references/media-assets.md

# Media Assets: Images, Video, Audio & Fonts

## Table of Contents
- [Stock Images](#stock-images)
- [Stock Video](#stock-video)
- [Stock Audio & Sound Effects](#stock-audio--sound-effects)
- [English Fonts](#english-fonts)
- [Chinese Fonts](#chinese-fonts)
- [Download Tips](#download-tips)

---

## Stock Images

All free for commercial and personal use. No attribution required (but appreciated).

| Name | URL | Scale | Notes |
|------|-----|-------|-------|
| **Unsplash** | unsplash.com | 1M+ photos | Natural, lifestyle aesthetic. Doesn't feel "stocky." API available. |
| **Pexels** | pexels.com | Large | Good search filters. Also has video. API available. |
| **Pixabay** | pixabay.com | Massive | Photos, illustrations, vectors, videos, music, SFX. One-stop shop. |
| **Kaboompics** | kaboompics.com | Thousands | Lifestyle/interior focus. Color palette provided with each photo. |
| **Shopify Stock Photos** | shopify.com/stock-photos | Thousands | By Shopify. E-commerce friendly. (Formerly Burst.) |
| **StockSnap** | stocksnap.io | Thousands | Hundreds added weekly. CC0 license. |

**Programmatic access:**
```bash
# Unsplash API (free, 50 req/hr)
curl "https://api.unsplash.com/search/photos?query=mountain&per_page=10" \
  -H "Authorization: Client-ID YOUR_ACCESS_KEY"

# Pexels API (free, 200 req/hr)
curl "https://api.pexels.com/v1/search?query=nature&per_page=10" \
  -H "Authorization: YOUR_API_KEY"

# Pixabay API (free, 100 req/min)
curl "https://pixabay.com/api/?key=YOUR_KEY&q=forest&image_type=photo"
```

## Stock Video

| Name | URL | Quality | Notes |
|------|-----|---------|-------|
| **Pexels Videos** | pexels.com/videos | HD/4K | Same license as Pexels photos. No attribution required. |
| **Pixabay Videos** | pixabay.com/videos | Various | Part of Pixabay ecosystem. |
| **Mixkit** | mixkit.co | HD/4K | Curated. By Envato. Trendy aesthetic. Also has music + SFX. |
| **Coverr** | coverr.co | HD | Good for website backgrounds. 7 new videos weekly. |

## Stock Audio & Sound Effects

| Name | URL | Scale | License | Notes |
|------|-----|-------|---------|-------|
| **Freesound** | freesound.org | 400,000+ | CC (varies per clip) | Collaborative database. 8M+ users. Search by tags/duration/format. |
| **Zapsplat** | zapsplat.com | 150,000+ | Free (attribution) | Professional quality. MP3 & WAV. Free account required. Updated daily. |
| **YouTube Audio Library** | youtube.com/audiolibrary | Thousands | Free for YouTube | No copyright claims. Genre/mood/instrument filters. Requires Google account. |
| **Mixkit SFX** | mixkit.co/free-sound-effects | Curated | Free | No account needed. High quality. |
| **Pixabay Audio** | pixabay.com/sound-effects | 120,000+ | Free, no attribution | Part of Pixabay. |
| **Uppbeat** | uppbeat.io | Curated | Free (3/month) | High quality. Limited free tier. |
| **ccMixter** | ccmixter.org | Thousands | CC | Remixes and instrumentals. Free for commercial use with credit. |

## English Fonts

| Name | URL | Scale | License | Notes |
|------|-----|-------|---------|-------|
| **Google Fonts** | fonts.google.com | 1,800+ families | Open source (SIL OFL / Apache) | De facto standard for web fonts. All free for personal + commercial. API for embedding. |
| **Font Squirrel** | fontsquirrel.com | Thousands | All commercial-use | Every font vetted. Excellent webfont generator tool. |
| **DaFont** | dafont.com | Huge | **Check each font** | Many decorative/display fonts. Many are free for personal use ONLY. |
| **Fontshare** | fontshare.com | Curated | Free personal + commercial | By Indian Type Foundry. High quality, professional. Modern selection. |
| **1001 Fonts** | 1001fonts.com | 30,000+ | Filter by license | Good license filtering. Clean interface. |
| **Uncut.wtf** | uncut.wtf | Small, curated | Free | Very high quality. Contemporary design focus. |
| **Bunny Fonts** | fonts.bunny.net | 1,510+ | Same as Google Fonts | GDPR-compliant Google Fonts drop-in replacement. EU CDN. No tracking. |

## Chinese Fonts

### Free for Commercial Use

| Name | URL | Style | Notes |
|------|-----|-------|-------|
| **思源黑体 (Source Han Sans / Noto Sans CJK)** | github.com/adobe-fonts/source-han-sans | Sans-serif, 7 weights | Adobe + Google. **The** go-to free CJK font. Covers SC/TC/JP/KR. |
| **思源宋体 (Source Han Serif / Noto Serif CJK)** | github.com/adobe-fonts/source-han-serif | Serif, 7 weights | Beautiful for body text. Same coverage as Sans. |
| **阿里巴巴普惠体** | fonts.alibabagroup.com | Modern sans, multiple weights | Alibaba official. Clean, professional. Free for all use. |
| **站酷字体系列** | zcool.com.cn/special/zcoolfonts/ | 7 display fonts | Community-created. Each has unique personality (高端黑, 庆科黄油体, etc.). |
| **霞鹜文楷** | github.com/lxgw/LxgwWenKai | Handwriting/楷书 | Open source. Beautiful for literary/elegant use. Active development. |

### Font Discovery & Aggregation

| Name | URL | What | Notes |
|------|-----|------|-------|
| **猫啃网** | maoken.com/all-fonts | Chinese free font directory | **Best single source** for finding free Chinese fonts. Clear license info. Regularly updated. |
| **100font** | 100font.com | Free commercial-use fonts | Clean interface. License verified for each font. |
| **字由** | hellofont.cn | Font management app | Desktop app for previewing/managing fonts. Some free, some paid. |

## Download Tips

- **Image search tip:** Most stock sites have APIs. For batch downloads, use the API instead of scraping.
- **gallery-dl** works on many image sites for batch download: `gallery-dl "URL"`
- **Font format priority:** OTF > TTF > WOFF2 (web only). OTF has better curves and features.
- **Chinese font file sizes:** CJK fonts are large (10-30MB per weight) due to glyph count. Source Han Sans full set is ~200MB.
- **License check:** DaFont and similar sites mix licenses. Always verify before commercial use. Google Fonts and 猫啃网 fonts are safe.
- **Bulk stock downloads:** Use `wget -i urls.txt` or `aria2c -i urls.txt` with a list of direct image URLs from API results.

### references/music.md

# Music & Audio Downloads

## Table of Contents
- [Free & Legal Music](#free--legal-music)
- [Download Tools](#download-tools)
- [Chinese Music Resources](#chinese-music-resources)
- [Podcasts](#podcasts)
- [Download Tips](#download-tips)

---

## Free & Legal Music

| Name | URL | Scale | License | Notes |
|------|-----|-------|---------|-------|
| **Bandcamp** | bandcamp.com | Millions of tracks | Varies (many "name your price") | Enter $0 for free. FLAC/WAV available. Best for indie music discovery. |
| **Free Music Archive** | freemusicarchive.org | 200K+ tracks | CC licenses | Direct MP3 download. Great for content creators needing licensed music. |
| **Jamendo** | jamendo.com | 240,000+ tracks | CC / royalty-free | Free for personal listening. Commercial license separate. Multi-format. |
| **Musopen** | musopen.org | Thousands | Public domain | Classical music recordings + sheet music. Professional quality. |
| **SoundCloud** | soundcloud.com | Massive | Varies | Many artists enable free downloads. Look for "Free Download" button. |
| **ccMixter** | ccmixter.org | Thousands | CC | Remixes and instrumentals. Free for commercial use with credit. |
| **YouTube Audio Library** | youtube.com/audiolibrary | Thousands | Free (YouTube creators) | No copyright claims. Sorted by genre/mood. Requires Google account. |
| **Internet Archive Audio** | archive.org/details/audio | Millions | Varies | Live concerts (Grateful Dead, Phish), old radio, public domain. |

## Download Tools

### spotDL -- Spotify Playlist Downloader

```bash
# Install
pip install spotdl

# Download a track
spotdl "https://open.spotify.com/track/TRACK_ID"

# Download entire playlist
spotdl "https://open.spotify.com/playlist/PLAYLIST_ID"

# Download album
spotdl "https://open.spotify.com/album/ALBUM_ID"

# Search and download
spotdl "artist - song name"

# Specify output format
spotdl --output "{artist} - {title}.{output-ext}" "URL"

# Specify audio format
spotdl --format mp3 "URL"    # or flac, ogg, opus, m4a
```

Matches Spotify tracks to YouTube, downloads with metadata + album art embedded.

### yt-dlp -- Audio Extraction

```bash
# Extract audio as MP3 (best quality)
yt-dlp -x --audio-format mp3 --audio-quality 0 "URL"

# Keep original format (usually opus/m4a -- best quality)
yt-dlp -x "URL"

# Extract audio from playlist
yt-dlp -x --audio-format mp3 --yes-playlist "PLAYLIST_URL"

# Download with metadata
yt-dlp -x --audio-format mp3 --embed-metadata --embed-thumbnail "URL"

# Batch download from file
yt-dlp -x --audio-format mp3 -a urls.txt
```

### Cobalt -- Quick Audio Grab

```bash
curl -X POST "https://YOUR-INSTANCE/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "VIDEO_OR_AUDIO_URL",
    "downloadMode": "audio",
    "audioFormat": "mp3",
    "audioBitrate": "320"
  }'
```

Supports YouTube, SoundCloud, TikTok audio, Twitter video audio.

## Chinese Music Resources

### Aggregator Players (Open Source)

| Name | URL | Platforms | What | Notes |
|------|-----|-----------|------|-------|
| **Listen 1** | listen1.github.io/listen1/ | Desktop, browser ext, mobile | Aggregates QQ Music, NetEase, KuGou, KuWo, Bilibili, Migu | Streams only, no download. Best all-in-one player. |
| **洛雪音乐助手 (LX Music)** | github.com/lyswhut/lx-music-desktop | Desktop + mobile | Multi-source music player | Supports custom sources. High-quality audio. Very popular. |
| **YesPlayMusic** | github.com/qier222/YesPlayMusic | Desktop | NetEase Cloud Music third-party client | Beautiful UI. Open source. |

### Download Sites

| Name | URL | What | Notes |
|------|-----|------|-------|
| **无损控 (Wusunk)** | wusunk.com | Lossless music downloads | FLAC, WAV, APE, MP3. Chinese interface. |
| **MyFreeMP3** | (domain changes frequently) | MP3 search & download | No registration. Search "MyFreeMP3 最新地址" for current domain. |

### Major Chinese Streaming Platforms (reference)

| Platform | URL | Free Tier |
|----------|-----|-----------|
| QQ Music | y.qq.com | Yes (with ads) |
| NetEase Cloud Music | music.163.com | Yes (with ads) |
| KuGou | kugou.com | Yes |
| KuWo | kuwo.cn | Yes |
| Migu Music | music.migu.cn | Yes |

For downloading from these platforms, LX Music or Listen 1 with custom sources is the most practical approach.

## Video Game & Soundtrack Music (VGM/OST)

| Name | URL | What | Notes |
|------|-----|------|-------|
| **KHInsider** | downloads.khinsider.com | Game soundtracks (MP3 + FLAC) | Massive catalog. Free download (may require free account). Covers retro through modern. |
| **VGMdb** | vgmdb.net | Soundtrack database (metadata, not downloads) | The IMDb of game/anime music. Album info, tracklists, scans. Use to identify, then download elsewhere. |
| **Zophar's Domain** | zophar.net | Retro game music (original formats) | NSF, SPC, VGM formats. For chiptune / retro. Needs a player (VGMPlay, foobar2000 + plugins). |
| **SquidBoard** | squid-board.org | VGM community + sharing | Forum-based. Good for rare/obscure soundtracks. Registration required. |
| **Internet Archive** | archive.org | Game OSTs + live recordings | Search "game name OST" — many uploaded as collections. Free. |

**VGM download tip:** Search YouTube for `"game name" OST full` → use `yt-dlp -x --audio-format mp3` to extract. Many complete OSTs are uploaded as single videos or playlists.

## Podcasts

| Name | URL | Platform | Notes |
|------|-----|----------|-------|
| **gPodder** | gpodder.github.io | Desktop (Win/Mac/Linux) | Best for batch downloading. Python-based. Syncs with gpodder.net. |
| **AntennaPod** | antennapod.org | Android | Best FOSS podcast app. Available on F-Droid. No tracking. |
| **PodcastToMP3** | podcasttomp3.com | Web | Search podcast name, download episodes as MP3. No install needed. |
| **yt-dlp** | github.com/yt-dlp/yt-dlp | CLI | Downloads podcasts from YouTube, Spotify, many platforms. |
| **Podcast Addict** | Google Play | Android | Most popular Android podcast app. Auto-download. Free with ads. |

**Podcast download via yt-dlp:**
```bash
# YouTube podcast
yt-dlp -x --audio-format mp3 "https://www.youtube.com/playlist?list=PODCAST_PLAYLIST"

# Any podcast RSS feed (use curl)
curl -s "RSS_FEED_URL" | grep -oP 'url="[^"]*\.mp3' | sed 's/url="//' > episodes.txt
aria2c -i episodes.txt -d ./podcast/
```

## Download Tips

- **Audio quality:** FLAC/WAV = lossless. MP3 320kbps = best lossy. MP3 128kbps = acceptable for speech. Opus is more efficient than MP3 at same bitrate.
- **For Spotify playlists:** spotDL is the most reliable CLI tool. It matches tracks on YouTube and downloads with full metadata. **Note:** spotDL can hit Spotify API rate limits (24h cooldown). If rate-limited, use `yt-dlp -x` to download from YouTube directly as a fallback.
- **yt-dlp `--audio-quality 0`** means best quality VBR (~245kbps for MP3). Use `--audio-quality 5` for ~130kbps if size matters.
- **Metadata embedding:** Both spotDL and yt-dlp can embed album art, artist, title via `--embed-metadata --embed-thumbnail`.
- **Chinese music tip:** Many songs restricted on one platform are available on another. LX Music's multi-source approach exploits this.

### references/search-techniques.md

# Search Techniques & Direct Link Extraction

## Table of Contents
- [Google Dorks](#google-dorks)
- [Combining Operators](#combining-operators)
- [Direct Download Link Extraction](#direct-download-link-extraction)
- [General Search Strategies](#general-search-strategies)
- [URL Verification](#url-verification)

---

## Google Dorks

### Core Operators

| Operator | Purpose | Example |
|----------|---------|---------|
| `filetype:` | Find specific file formats | `filetype:pdf "machine learning"` |
| `intitle:` | Words in page title | `intitle:"index of" mp4` |
| `inurl:` | Words in URL | `inurl:download "filename"` |
| `site:` | Restrict to domain | `site:github.com "project"` |
| `"exact phrase"` | Exact string match | `"introduction to algorithms"` |
| `-word` | Exclude term | `python tutorial -snake -youtube` |
| `OR` | Either term | `filetype:epub OR filetype:pdf "book title"` |
| `before:YYYY-MM-DD` | Before date | `site:arxiv.org "LLM" after:2025-01-01` |
| `after:YYYY-MM-DD` | After date | Same as above |
| `intext:` | Words in page body | `intext:"download link" "software name"` |

### Finding Specific File Types

```
# Ebooks
"book title" filetype:epub OR filetype:pdf OR filetype:mobi

# Academic papers
"paper title" filetype:pdf site:arxiv.org OR site:researchgate.net

# Spreadsheets
"dataset name" filetype:xlsx OR filetype:csv

# Presentations
"topic" filetype:pptx OR filetype:pdf "slides"

# Subtitles
"movie name" filetype:srt OR filetype:ass

# Source code / configs
"project" filetype:yml OR filetype:json site:github.com

# Software
"app name" filetype:dmg OR filetype:exe OR filetype:zip "download"
```

### Finding Open Directories

Open directories are web servers with directory listing enabled -- essentially exposed file servers.

```
# Generic open directory
intitle:"index of" "parent directory" "filename"

# Music
intitle:"index of" "mp3" "artist name"
intitle:"index of" "flac" "album name"

# Video
intitle:"index of" "mkv" OR "mp4" "movie name"

# Books
intitle:"index of" "pdf" OR "epub" "book title"

# FTP servers
intitle:"index of" inurl:ftp "keyword"

# Size-sorted directories (often more useful)
intitle:"index of" "last modified" "size" "description" "keyword"
```

### Finding Resources on Specific Sites

```
# GitHub repos/releases
site:github.com "releases" "filename.zip"

# Archive.org
site:archive.org "title" filetype:pdf

# Reddit discussions about downloads
site:reddit.com "download" "resource name"

# Academic sources
site:arxiv.org OR site:scholar.google.com "topic"

# Specific wiki/doc pages
site:docs.google.com OR site:notion.so "topic"
```

## Combining Operators

The real power is in combining operators for precision targeting.

### Patterns for Common Needs

```
# Find a specific textbook PDF
"textbook title" "author" filetype:pdf -site:amazon.com -site:scribd.com

# Find course materials
"course name" "syllabus" OR "slides" OR "notes" filetype:pdf site:.edu

# Find datasets
"dataset name" filetype:csv OR filetype:json OR filetype:parquet site:github.com OR site:kaggle.com

# Find software documentation
"software name" "documentation" OR "manual" filetype:pdf

# Find presentation slides from conferences
"conference name 2025" "presentation" OR "slides" filetype:pdf OR filetype:pptx

# Find open-access paper versions
"paper title" filetype:pdf -site:sciencedirect.com -site:springer.com -site:wiley.com

# Find Chinese resources
"资源名" filetype:pdf site:pan.baidu.com OR site:aliyundrive.com
```

### Date-Scoped Searches

```
# Recent results only
"topic" after:2025-06-01

# Specific year range
"annual report" after:2024-01-01 before:2025-01-01 filetype:pdf
```

## Direct Download Link Extraction

### Cloud Storage Services

| Service | Share URL Pattern | Direct Download URL |
|---------|------------------|-------------------|
| **Google Drive** | `drive.google.com/file/d/FILE_ID/view` | `https://drive.google.com/uc?export=download&id=FILE_ID` |
| **Dropbox** | `dropbox.com/s/HASH/file?dl=0` | Change `?dl=0` to `?dl=1`, or replace `www.dropbox.com` with `dl.dropboxusercontent.com` |
| **GitHub Releases** | `github.com/user/repo/releases` | `https://github.com/user/repo/releases/download/TAG/filename` |
| **GitHub Raw** | `github.com/user/repo/blob/...` | `https://raw.githubusercontent.com/user/repo/branch/path/to/file` |
| **OneDrive** | `onedrive.live.com/...` | Append `&download=1` to embed URL |
| **MEGA** | `mega.nz/file/...` | Use `megadl "URL"` (install: `brew install megatools`) |

### Extracting URLs from Tools

```bash
# Get direct video/audio stream URL
yt-dlp -g "URL"

# Get direct image URLs from gallery
gallery-dl -g "URL"

# Follow redirects to find final URL
curl -Ls -o /dev/null -w '%{url_effective}' "SHORT-URL"

# Get headers (check content-type, file size)
curl -I "URL"

# Resolve shortened URL
curl -sI "https://bit.ly/xxx" | grep -i location
```

### Google Drive Large File Workaround

For files >100MB, Google Drive shows a virus scan warning. Bypass:

```bash
# Method: use cookies from confirmation page
FILE_ID="YOUR_FILE_ID"
curl -c /tmp/gdrive-cookies "https://drive.google.com/uc?export=download&id=${FILE_ID}" | \
  grep -oP 'confirm=\K[^&]+' | \
  xargs -I{} curl -b /tmp/gdrive-cookies -L -o output \
  "https://drive.google.com/uc?export=download&confirm={}&id=${FILE_ID}"

# Or use gdown (Python)
pip install gdown
gdown "https://drive.google.com/uc?id=FILE_ID"
```

## General Search Strategies

### Strategy 1: Escalating Search

Start specific, broaden if needed:

1. **Exact name search:** `"exact filename or title"` + `filetype:` extension
2. **Add source sites:** `site:github.com OR site:archive.org`
3. **Open directory search:** `intitle:"index of"` + filename
4. **Chinese cloud drives:** Search on 猫狸盘搜 or 优聚搜 (see `cloud-search.md`)
5. **Reddit/forum search:** `site:reddit.com "resource name" download`

### Strategy 2: Alternative Names

Resources often exist under different names:
- Try original language title AND translated title
- Try abbreviated names / common nicknames
- Try ISBN for books, DOI for papers, IMDB ID for movies
- For Chinese content, try both simplified and traditional Chinese

### Strategy 3: Source-Specific Approaches

| Resource Type | Best Search Approach |
|--------------|---------------------|
| Ebooks | Anna's Archive → Z-Library → Google `filetype:epub/pdf` → cloud drive search |
| Academic papers | DOI on Sci-Hub → Google Scholar → CORE → arXiv |
| Software | Package manager → GitHub releases → official site |
| Videos | yt-dlp (if URL known) → torrent search → cloud drive search |
| Music | spotDL (Spotify URL) → yt-dlp (YouTube) → Bandcamp/FMA |
| Images | gallery-dl (gallery URL) → stock sites → Google Images |
| Chinese anything | Cloud drive search (猫狸盘搜/优聚搜) → Bilibili → Baidu |

### Strategy 4: When You Can't Find It

1. **Check if it exists legally free:** Many resources are officially free but hard to find. Check official sites first.
2. **Check Internet Archive:** `site:archive.org "title"` -- surprisingly rich collection.
3. **Check Reddit:** `site:reddit.com "title" download OR link` -- communities often share sources.
4. **Use Chinese search for Chinese content:** Baidu > Google for Chinese resources. Use 网盘搜索 engines.
5. **Ask in communities:** r/Piracy wiki, r/opendirectories, relevant Discord servers.

## URL Verification

Before downloading, always verify:

```bash
# Check if URL is alive and get file info
curl -I "URL"
# Look for: HTTP 200, Content-Length, Content-Type

# Check if URL supports resume
curl -I "URL" | grep -i accept-ranges
# "Accept-Ranges: bytes" = supports resume

# Verify file size matches expected
curl -sI "URL" | grep -i content-length

# Test download speed (download first 1MB)
curl -o /dev/null -w "Speed: %{speed_download} bytes/sec\n" -r 0-1048576 "URL"

# Validate a webpage exists (no download)
wget --spider "URL"
```

### references/software.md

# Software Downloads

## Table of Contents
- [Open Source Repositories](#open-source-repositories)
- [Package Managers (CLI)](#package-managers-cli)
- [Software Archives](#software-archives)
- [Portable Software](#portable-software)
- [Chinese Software Sites](#chinese-software-sites)
- [Drivers](#drivers)
- [Download Tips](#download-tips)

---

## Open Source Repositories

| Name | URL | What | Notes |
|------|-----|------|-------|
| **GitHub Releases** | github.com | Official binaries for most OSS | Check project's "Releases" tab. Direct download links. |
| **F-Droid** | f-droid.org | FOSS Android apps (4,000+) | Built from source. No tracking/ads. Best Play Store alternative. |
| **SourceForge** | sourceforge.net | 500K+ projects | Cleaned up from 2015 adware era. Still hosts many active + legacy projects. |
| **FossHub** | fosshub.com | Curated FOSS | No adware, no bundles. Direct downloads. Malware-scanned. |
| **Flathub** | flathub.org | Linux Flatpak apps | Sandboxed. Works across distros. Best for Linux desktop. |
| **Codeberg** | codeberg.org | Git hosting (non-profit) | GitHub alternative. Germany-based. Growing. |

## Package Managers (CLI)

These are the most agent-friendly way to install software -- single command, no browser needed.

### macOS

```bash
# Homebrew (the standard)
brew install <package>           # CLI tools
brew install --cask <app>        # GUI apps
brew search <query>              # Find packages
brew info <package>              # Package details
brew update && brew upgrade      # Update all

# Examples
brew install ffmpeg yt-dlp aria2 wget jq
brew install --cask vlc firefox visual-studio-code
```

### Windows

```powershell
# winget (built into Windows 10/11)
winget install <package>
winget search <query>
winget upgrade --all

# Chocolatey
choco install <package>
choco search <query>
choco upgrade all

# Scoop (user-level, no admin needed)
scoop install <package>
scoop search <query>
scoop update *
```

| Manager | Platform | Strengths | Install |
|---------|----------|-----------|---------|
| **Homebrew** | macOS/Linux | De facto standard for macOS. Huge catalog. | `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| **winget** | Windows 10/11 | Built-in. Microsoft-verified. | Pre-installed on recent Windows. |
| **Chocolatey** | Windows | Largest Windows package catalog. Mature (since 2011). | `Set-ExecutionPolicy Bypass; iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))` |
| **Scoop** | Windows | Portable/dev tools. No admin needed. Lightweight. | `irm get.scoop.sh \| iex` |

## Software Archives

For finding specific versions or less common software.

| Name | URL | What | Notes |
|------|-----|------|-------|
| **Ninite** | ninite.com | Bulk Windows installer | Select apps, one installer does all. No toolbars. **Gold standard for fresh PC setup.** |
| **Softpedia** | softpedia.com | Huge software catalog | Win/Mac/Linux/Android. Virus-scanned. Includes older versions. |
| **MajorGeeks** | majorgeeks.com | Curated downloads | No bloatware. Loved by tech pros. Trusted since 2002. |
| **FileHippo** | filehippo.com | Software with version history | Good for finding specific older versions. |
| **PortableApps** | portableapps.com | 400+ portable Windows apps | Run from USB/cloud. No installation. App store-like launcher. |
| **MacUpdate** | macupdate.com | macOS software catalog | Curated. Both free and paid Mac apps. |

## Portable Software

No installation required. Run from USB, cloud drive, or any folder.

| Name | URL | Scale | Notes |
|------|-----|-------|-------|
| **PortableApps.com** | portableapps.com | 400+ apps | Platform with launcher. Open source SDK. |
| **Portable Freeware Collection** | portablefreeware.com | Large | Community-curated database. User-tested. |
| **Portapps** | portapps.io | Growing | Modern approach. Auto-update. GitHub-hosted. |

## Chinese Software Sites

| Name | URL | Focus | Trust Level | Notes |
|------|-----|-------|-------------|-------|
| **423Down** | 423down.com | Green/portable, ad-free versions | High | One of the most trusted. 10+ year track record. Clean, no-nonsense. |
| **果核剥壳 (Ghxi)** | ghxi.com | Green software, system ISOs | High | Very popular. Regular updates. Some content behind registration. |
| **异次元软件世界 (iPlaySoft)** | iplaysoft.com | Reviews + downloads | High | High-quality reviews. Focus on legitimate/OSS tools. Since 2006. |
| **小众软件 (Appinn)** | appinn.com | Niche/useful tools | High | Community-driven discovery. Active community. |
| **腾讯软件中心** | pc.qq.com | Mainstream software | Very High | Tencent official. Verified sources. No bundleware. Limited catalog. |
| **MacWk** | macwk.cn (check current) | macOS premium apps | Medium | Popular among Chinese Mac users. Domain may change. |

## Drivers

**Rule #1:** Always download from the **manufacturer's official site** first.

### Official Sources

| Manufacturer | URL | Notes |
|-------------|-----|-------|
| **NVIDIA** | nvidia.com/drivers | GeForce Experience for auto-detect. |
| **AMD** | amd.com/en/support | AMD Software: Adrenalin Edition. |
| **Intel** | intel.com/content/www/us/en/download-center/home.html | Driver & Support Assistant auto-detects hardware. |
| **Realtek** | realtek.com/downloads | Audio, Ethernet, WiFi. |

### Third-Party (when manufacturer site fails)

| Name | URL | Notes |
|------|-----|-------|
| **Station Drivers** | station-drivers.com | Community-maintained archive. Good for rare/older hardware. |
| **Snappy Driver Installer** | sdi-tool.org | Open source, offline driver installer. Downloads driver packs. Best for technicians. |
| **Driver Booster** | iobit.com/en/driver-booster.php | Automated updater. Free version available. Decline extra offers during install. |

## Download Tips

- **Agent priority:** Package manager > GitHub releases > official website > archive sites. Package managers are one command, no browser needed.
- **Verify downloads:** Check SHA256/MD5 hashes when provided. `shasum -a 256 file` on macOS.
- **Avoid bundleware:** Ninite and package managers are clean. For manual downloads, always choose "Custom/Advanced" install and uncheck extras.
- **GitHub releases direct link pattern:** `https://github.com/user/repo/releases/download/TAG/filename` -- predictable, scriptable.
- **For Windows on macOS VM:** Ninite + winget cover 90% of needs. No need to visit sketchy download sites.

### references/tools-reference.md

# CLI Tools Reference

## Table of Contents
- [yt-dlp](#yt-dlp)
- [gallery-dl](#gallery-dl)
- [aria2](#aria2)
- [curl](#curl)
- [wget](#wget)
- [cobalt API](#cobalt-api)
- [Companion Tools](#companion-tools)
- [Tool Selection Guide](#tool-selection-guide)
- [Quick Install](#quick-install)

---

## yt-dlp

Video/audio downloader supporting 1800+ sites. **The most important tool in the stack.**

| | |
|---|---|
| Install | `brew install yt-dlp` (also needs `brew install ffmpeg`) |
| Config | `~/.config/yt-dlp/config` |

### Essential Commands

```bash
# List formats (ALWAYS do this first for quality control)
yt-dlp -F "URL"

# Best 1080p
yt-dlp -f "bv[height<=1080]+ba/b[height<=1080]" "URL"

# Specific format by ID (from -F output)
yt-dlp -f 137+140 "URL"

# Audio only → MP3
yt-dlp -x --audio-format mp3 --audio-quality 0 "URL"

# Audio only → keep original format (best quality)
yt-dlp -x "URL"

# With subtitles
yt-dlp --write-subs --sub-lang en,zh --embed-subs "URL"

# All subtitles
yt-dlp --write-subs --all-subs "URL"

# Embed metadata + thumbnail
yt-dlp --embed-metadata --embed-thumbnail "URL"

# Download thumbnail only
yt-dlp --write-thumbnail --skip-download "URL"
```

### Playlist & Batch

```bash
# Full playlist
yt-dlp --yes-playlist "PLAYLIST_URL"

# Playlist range
yt-dlp --playlist-items 1,3,5-7 "PLAYLIST_URL"

# Entire channel
yt-dlp "https://www.youtube.com/@CHANNEL"

# Batch from file
yt-dlp -a urls.txt

# Skip already downloaded
yt-dlp --download-archive archive.txt "URL"
```

### Auth & Network

```bash
# Cookies from browser (easiest auth)
yt-dlp --cookies-from-browser chrome "URL"
yt-dlp --cookies-from-browser firefox "URL"

# Cookies file
yt-dlp --cookies cookies.txt "URL"

# Proxy
yt-dlp --proxy socks5://127.0.0.1:1080 "URL"

# Geo-bypass
yt-dlp --geo-bypass-country US "URL"

# Rate limit
yt-dlp --limit-rate 5M "URL"

# Resume
yt-dlp --no-overwrites -c "URL"
```

### Agent Automation Flags

```bash
# Get metadata as JSON (no download) -- CRITICAL for agent use
yt-dlp -j --no-download "URL"

# Get direct download URL only (pipe to aria2/curl)
yt-dlp -g "URL"

# Output template
yt-dlp -o "%(title)s.%(ext)s" "URL"
yt-dlp -o "%(uploader)s/%(title)s.%(ext)s" "URL"
yt-dlp -o "%(playlist_title)s/%(playlist_index)03d - %(title)s.%(ext)s" "URL"
```

### Config File (`~/.config/yt-dlp/config`)

```
-f bestvideo[height<=1080]+bestaudio/best[height<=1080]
-o %(title)s.%(ext)s
--embed-metadata
--embed-thumbnail
--download-archive ~/.config/yt-dlp/archive.txt
```

---

## gallery-dl

Image gallery downloader. 170+ sites (Pixiv, Twitter/X, Reddit, Instagram, Danbooru, ArtStation, Flickr, etc.).

| | |
|---|---|
| Install | `brew install gallery-dl` or `pip install gallery-dl` |
| Config | `~/.config/gallery-dl/config.json` |

### Essential Commands

```bash
# Basic download
gallery-dl "URL"

# To specific directory
gallery-dl -d ./downloads "URL"

# Custom filename
gallery-dl -f "{category}_{id}_{num}.{extension}" "URL"

# With authentication
gallery-dl --cookies-from-browser firefox "URL"

# Download range
gallery-dl --range 1-50 "URL"

# Filter by dimensions
gallery-dl --filter "width >= 1920 and height >= 1080" "URL"

# Filter by engagement
gallery-dl --filter "likes >= 100" "URL"

# Filter by date
gallery-dl --filter "date >= datetime(2024,1,1)" "URL"

# Proxy
gallery-dl --proxy socks5://127.0.0.1:1080 "URL"

# Batch from file
gallery-dl -i urls.txt
```

### Agent Automation Flags

```bash
# Get URLs only (no download) -- pipe to aria2
gallery-dl -g "URL"

# Dump JSON metadata (no download)
gallery-dl -j "URL"

# List supported extractors
gallery-dl --list-modules
```

### OAuth Setup (one-time)

```bash
gallery-dl oauth:reddit
gallery-dl oauth:deviantart
gallery-dl oauth:flickr
gallery-dl oauth:tumblr
```

### Config File (`~/.config/gallery-dl/config.json`)

```json
{
    "extractor": {
        "base-directory": "~/Downloads/gallery-dl/",
        "twitter": {
            "cookies-from-browser": ["firefox"],
            "text-tweets": false,
            "retweets": false
        },
        "reddit": {
            "comments": 0,
            "morecomments": false
        }
    },
    "downloader": {
        "rate": "2M",
        "retries": 3
    }
}
```

---

## aria2

Multi-connection download accelerator. Handles HTTP, FTP, BitTorrent, Metalink. **Best for large files and torrents.**

| | |
|---|---|
| Install | `brew install aria2` |

### Essential Commands

```bash
# Fast download (16 connections)
aria2c -x 16 -s 16 "URL"

# To specific directory
aria2c -d ~/Downloads "URL"

# Custom filename
aria2c -o output.zip "URL"

# Resume
aria2c -c "URL"

# Multiple mirrors
aria2c "https://mirror1.com/file.iso" "https://mirror2.com/file.iso"

# Custom headers
aria2c --header="Authorization: Bearer TOKEN" "URL"
aria2c --header="Referer: https://source.com" "URL"

# Batch from file
aria2c -i urls.txt

# Speed limit
aria2c --max-download-limit=5M "URL"

# Proxy
aria2c --all-proxy=socks5://127.0.0.1:1080 "URL"

# macOS: skip pre-allocation for speed
aria2c --file-allocation=none "URL"
```

### BitTorrent

```bash
# Magnet link
aria2c "magnet:?xt=urn:btih:HASH"

# Torrent file
aria2c file.torrent

# No seeding after complete
aria2c --seed-ratio=0.0 "magnet:?xt=..."

# Select specific files
aria2c --select-file=1,3,5 file.torrent

# Limit upload
aria2c --max-upload-limit=1M "magnet:?xt=..."
```

### JSON-RPC Daemon (Agent Automation)

```bash
# Start daemon
aria2c --daemon --enable-rpc --rpc-listen-port=6800

# Full daemon with options
aria2c --enable-rpc --rpc-listen-all=true --rpc-allow-origin-all=true

# Add download via RPC
curl -s http://localhost:6800/jsonrpc \
  -d '{"jsonrpc":"2.0","id":"1","method":"aria2.addUri","params":[["URL"],{"dir":"/tmp/downloads"}]}'

# Check active downloads
curl -s http://localhost:6800/jsonrpc \
  -d '{"jsonrpc":"2.0","id":"2","method":"aria2.tellActive","params":[]}'

# Pause
curl -s http://localhost:6800/jsonrpc \
  -d '{"jsonrpc":"2.0","id":"3","method":"aria2.pause","params":["GID"]}'

# Remove
curl -s http://localhost:6800/jsonrpc \
  -d '{"jsonrpc":"2.0","id":"4","method":"aria2.remove","params":["GID"]}'
```

Python library: `pip install aria2p`

---

## curl

Swiss-army knife for HTTP. Pre-installed on macOS.

### Essential Commands

```bash
# Download (save with remote filename)
curl -O "URL"

# Custom filename
curl -o output.zip "URL"

# Follow redirects (essential!)
curl -L -O "URL"

# Resume
curl -C - -O "URL"

# Custom headers
curl -H "Authorization: Bearer TOKEN" -O "URL"
curl -H "Referer: https://source.com" -O "URL"

# Cookies
curl -b cookies.txt -O "URL"
curl -b "session=abc123" -O "URL"

# Show headers only (check file size/type before download)
curl -I "URL"

# Silent mode
curl -s -O "URL"

# POST JSON (API downloads)
curl -X POST -H "Content-Type: application/json" \
     -d '{"url":"..."}' "https://api.example.com/download"

# Follow redirect and get final URL
curl -Ls -o /dev/null -w '%{url_effective}' "SHORT-URL"

# Proxy
curl -x socks5://127.0.0.1:1080 -O "URL"

# Parse JSON response
curl -s "API_URL" | jq '.items[].url'
```

---

## wget

Best for recursive downloads and site mirroring.

### Essential Commands

```bash
# Basic download
wget "URL"

# To specific directory
wget -P ~/Downloads "URL"

# Custom filename
wget -O output.zip "URL"

# Resume
wget -c "URL"

# Custom headers
wget --header="Authorization: Bearer TOKEN" "URL"

# Batch from file
wget -i urls.txt

# Spider (check URL, no download)
wget --spider "URL"
```

### Recursive Download

```bash
# Mirror entire website
wget --mirror --convert-links --adjust-extension --page-requisites --no-parent "URL"

# Download all PDFs from a page
wget -r -l 1 -A "*.pdf" "URL"

# Download all images
wget -r -l 1 -A "*.jpg,*.png,*.gif,*.webp" "URL"

# Recursive with depth limit
wget -r -l 3 --no-parent "URL"

# Polite crawling (wait between requests)
wget --wait=2 --random-wait -r "URL"
```

---

## cobalt API

Clean social media downloader. YouTube, TikTok, Instagram, Twitter, Reddit, SoundCloud, 30+ sites.

| | |
|---|---|
| Web | cobalt.tools |
| Self-host | Docker (`docker-compose up -d`) |
| Note | Public API has bot protection. Self-host for agent use. |

### API Calls (POST to instance root)

```bash
# Video
curl -X POST "https://YOUR-INSTANCE/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"url": "VIDEO_URL"}'

# Audio only
curl -X POST "https://YOUR-INSTANCE/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"url": "URL", "downloadMode": "audio", "audioFormat": "mp3", "audioBitrate": "320"}'

# Specific quality
curl -X POST "https://YOUR-INSTANCE/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"url": "URL", "videoQuality": "1080"}'
```

### Parameters

| Param | Values | Default |
|-------|--------|---------|
| `url` | string (required) | -- |
| `downloadMode` | `auto` / `audio` / `mute` | `auto` |
| `videoQuality` | `max`/`4320`/`2160`/`1080`/`720`/`480`/`360`/`144` | `1080` |
| `audioFormat` | `best`/`mp3`/`ogg`/`wav`/`opus` | `mp3` |
| `audioBitrate` | `320`/`256`/`128`/`96`/`64`/`8` | `128` |
| `filenameStyle` | `classic`/`pretty`/`basic`/`nerdy` | `basic` |

### Response Types

| Type | Action |
|------|--------|
| `tunnel` | Download from returned `url` |
| `redirect` | Follow redirect URL |
| `picker` | Multiple items -- agent picks |
| `error` | Check error code |

---

## Companion Tools

| Tool | Install | Purpose |
|------|---------|---------|
| **ffmpeg** | `brew install ffmpeg` | Video/audio conversion, merging, extraction |
| **jq** | `brew install jq` | Parse JSON from yt-dlp, curl, APIs |
| **megatools** | `brew install megatools` | Download from MEGA.nz (`megadl "URL"`) |
| **rclone** | `brew install rclone` | Sync Google Drive, OneDrive, S3, etc. |
| **you-get** | `pip install you-get` | Chinese video sites (Youku, iQiyi, Bilibili alt) |
| **streamlink** | `pip install streamlink` | Live stream recording |
| **mediainfo** | `brew install media-info` | Inspect media file metadata |
| **transmission-cli** | `brew install transmission-cli` | Torrent daemon + remote control |
| **webtorrent-cli** | `npm i -g webtorrent-cli` | Quick torrent download, stream to VLC |
| **spotdl** | `pip install spotdl` | Spotify playlist download |

## Tool Selection Guide

| Scenario | Tool |
|----------|------|
| Video/audio from streaming/social sites | **yt-dlp** |
| Quick social media grab (no setup) | **cobalt** |
| Batch images from galleries | **gallery-dl** |
| Large file (>100MB) | **aria2c** `-x 16 -s 16` |
| Torrent / magnet link | **aria2c** |
| Mirror a website | **wget** `--mirror` |
| Download all PDFs from a page | **wget** `-r -A "*.pdf"` |
| API interaction | **curl** |
| Check URL / file info | **curl** `-I` or **wget** `--spider` |
| Spotify playlists | **spotdl** |
| Google Drive / OneDrive sync | **rclone** |
| MEGA downloads | **megatools** (`megadl`) |

## Quick Install

```bash
# Essential toolkit (macOS)
brew install yt-dlp ffmpeg gallery-dl aria2 wget jq

# Optional
npm install -g webtorrent-cli
pip install spotdl aria2p you-get streamlink

# Verify
yt-dlp --version && gallery-dl --version && aria2c --version
```

### references/video.md

# Video, Film & TV Downloads

## Table of Contents
- [Torrent Sites](#torrent-sites)
- [Torrent Search Engines](#torrent-search-engines)
- [Direct Download (DDL) Sites](#direct-download-ddl-sites)
- [Subtitle Sites](#subtitle-sites)
- [Chinese Video Resources](#chinese-video-resources)
- [Anime](#anime)
- [Online Video Downloaders](#online-video-downloaders)
- [Download Tips](#download-tips)

---

## Torrent Sites

RARBG closed in 2023. These are the current active alternatives.

| Name | URL | Focus | Notes |
|------|-----|-------|-------|
| **YTS** | yts.mx | Movies (small x265 files) | 720p/1080p/2160p. Compact encodes. Great for limited bandwidth. |
| **1337x** | 1337x.to | General (movies, TV, games, music) | Best all-around torrent site since RARBG's demise. Clean UI. |
| **TorrentGalaxy** | torrentgalaxy.to | General | Good RARBG replacement. Has IMDB ratings, screenshots. |
| **EZTV** | eztvx.to | TV shows | Dedicated TV tracker. Episode packs and singles. |
| **Nyaa** | nyaa.si | Anime, manga, Japanese media | The anime torrent site. Also manga and live-action Japanese content. |
| **RuTracker** | rutracker.org | General (Russian + international) | Massive catalog. Registration required. Russian interface but has English content. |

## Torrent Search Engines

Aggregate results across multiple torrent sites.

| Name | URL | Notes |
|------|-----|-------|
| **Snowfl** | snowfl.com | Real-time aggregation. Clean, fast. Shows health/seeds. |
| **BitSearch** | bitsearch.to | Indexes 46M+ torrents. DHT crawling. No tracking. (Formerly solidtorrents.to.) |
| **TorrentSeeker** | torrentseeker.com | Google Custom Search-based. Searches multiple trackers. |
| **BTDigg** | btdig.com | DHT search engine. Finds torrents by content, not trackers. |

## Direct Download (DDL) Sites

No torrent client needed. Files hosted on filehosters (1fichier, Rapidgator, etc.).

| Name | URL | Focus | Notes |
|------|-----|-------|-------|
| **Pahe** | pahe.ink | Movies & TV (x265 small encodes) | Excellent quality-to-size ratio. Multiple mirrors. |
| **DDLValley** | ddlvalley.me | Movies, TV, software | Multiple filehost mirrors. |
| **RleaseBB** | rlsbb.ru | Scene releases | Tracks scene releases with DDL links. |

**Tip:** DDL sites often use filehosters with download limits. A Real-Debrid or AllDebrid subscription (~$5/mo) unlocks premium speeds on most hosters and can also cache torrents.

## Subtitle Sites

| Name | URL | Languages | Notes |
|------|-----|-----------|-------|
| **SubDL** | subdl.com | 100+ languages | Modern UI. API available. Large collection. |
| **OpenSubtitles** | opensubtitles.com | 60+ languages | Largest subtitle database. API (requires account). |
| **射手网 (assrt.net)** | assrt.net | Chinese + English | Shooter subtitle replacement. Community uploads. |
| **字幕库** | zimuku.org | Chinese + bilingual | Large Chinese subtitle collection. Active community. |
| **ChineseSubFinder** | github.com/ChineseSubFinder | Chinese (automated) | CLI tool. Auto-matches Chinese subtitles to your media library. Integrates with Emby/Jellyfin/Plex. |

## Chinese Video Resources

| Name | URL | What | Notes |
|------|-----|------|-------|
| **BT之家1LOU站** | 1lou.me (check current) | General Chinese torrents | Active community. Movies, TV, anime. |
| **音范丝** | yinfans.me | 4K Blu-ray, Hi-Res audio | High-quality encodes. Remux and 4K HDR focus. |
| **人人影视** | (discontinued) | Was the biggest fan-sub group | Shut down. Legacy torrents still circulate. |
| **PT sites (private)** | Various | High-quality encodes | HDSKY, M-Team, CHDBits, TTG -- invite only. Best quality but hard to get in. |

## Anime

| Name | URL | What | Notes |
|------|-----|------|-------|
| **Nyaa** | nyaa.si | Anime torrents | Primary anime torrent source. Fansubs + official rips. |
| **SubsPlease** | subsplease.org | Simulcast rips | Rips from Crunchyroll/Funimation within hours of airing. Available on Nyaa too. |
| **AnimeTosho** | animetosho.org | Anime DDL + torrents | Mirrors Nyaa uploads with DDL links. NZB available. |
| **AniList** | anilist.co | Tracking (not download) | Track what you've watched. Community recommendations. |
| **Bilibili** | bilibili.com | Licensed anime streaming (CN) | Many anime legally available in China. Use yt-dlp to download. |

## Online Video Downloaders

### yt-dlp (primary tool -- supports 1800+ sites)

```bash
# Best 1080p video
yt-dlp -f "bv[height<=1080]+ba/b[height<=1080]" "URL"

# List formats first
yt-dlp -F "URL"

# Download with subtitles
yt-dlp --write-subs --sub-lang en,zh --embed-subs "URL"

# Audio only (MP3)
yt-dlp -x --audio-format mp3 "URL"

# Bilibili (need cookies for members-only)
yt-dlp --cookies-from-browser chrome "https://www.bilibili.com/video/BV..."

# Twitter/X video
yt-dlp "https://twitter.com/user/status/ID"

# TikTok (no watermark)
yt-dlp "https://www.tiktok.com/@user/video/ID"

# Download entire playlist
yt-dlp --yes-playlist "PLAYLIST_URL"

# Get metadata only (no download)
yt-dlp -j --no-download "URL"
```

### Cobalt

| | |
|---|---|
| **Web** | cobalt.tools |
| **API** | Self-host via Docker for agent use |
| **Supports** | YouTube, TikTok, Instagram, Twitter, Reddit, SoundCloud, 30+ sites |

```bash
# API call (self-hosted instance)
curl -X POST "https://YOUR-INSTANCE/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"url": "VIDEO_URL", "videoQuality": "1080"}'
```

Clean, no-ads web UI for casual use. Self-host for automation.

## Download Tips

- **Quality tiers:** Remux (untouched Blu-ray) > Encode (x265/x264) > WEB-DL > WEBRip > CAM. For most people, x265 1080p is the sweet spot (good quality, small size).
- **Torrent client for agent use:** `aria2c "magnet:?xt=..."` -- handles HTTP + torrents in one tool. Use `--seed-ratio=0.0` to stop after download.
- **Verify before downloading:** `yt-dlp -F "URL"` shows all available formats with resolution, codec, and file size.
- **For Chinese dramas/shows:** Network search (网盘搜索) is often faster than torrents. See `cloud-search.md`.
- **Subtitle auto-matching:** ChineseSubFinder for Chinese subs; Bazarr for multi-language (integrates with Sonarr/Radarr).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hacklyc",
  "slug": "download-anything",
  "displayName": "Download Anything",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771611661109,
    "commit": "https://github.com/openclaw/skills/commit/177b5f2648aeaa6b2f78273d0364e587dd17607c"
  },
  "history": []
}
```

### scripts/dl-audio.sh

```shell
#!/usr/bin/env bash
# Extract audio from a URL.
# Usage: dl-audio.sh URL [FORMAT] [OUTPUT_DIR]
#   FORMAT: mp3 (default), opus, flac, wav, best
#   OUTPUT_DIR: directory to save to (default: current dir)
set -e

URL="${1:?Usage: dl-audio.sh URL [FORMAT] [OUTPUT_DIR]}"
FORMAT="${2:-mp3}"
OUTPUT_DIR="${3:-.}"

mkdir -p "$OUTPUT_DIR"

yt-dlp \
    -x \
    --audio-format "$FORMAT" \
    --audio-quality 0 \
    --embed-metadata \
    --embed-thumbnail \
    -o "$OUTPUT_DIR/%(title)s.%(ext)s" \
    "$URL"
```

### scripts/dl-file.sh

```shell
#!/usr/bin/env bash
# Fast multi-thread file download via aria2.
# Usage: dl-file.sh URL [OUTPUT_PATH]
#   OUTPUT_PATH: full path or directory (default: current dir, auto-detect filename)
set -e

URL="${1:?Usage: dl-file.sh URL [OUTPUT_PATH]}"
OUTPUT="${2:-}"

ARGS=(
    -x16        # 16 connections per server
    -s16        # 16 splits
    -k1M        # 1MB minimum split size
    --max-tries=3
    --retry-wait=3
    --continue=true
    --auto-file-renaming=false
    --console-log-level=notice
)

if [[ -n "$OUTPUT" ]]; then
    if [[ -d "$OUTPUT" ]]; then
        ARGS+=(-d "$OUTPUT")
    else
        ARGS+=(-d "$(dirname "$OUTPUT")" -o "$(basename "$OUTPUT")")
    fi
fi

aria2c "${ARGS[@]}" "$URL"
```

### scripts/dl-gallery.sh

```shell
#!/usr/bin/env bash
# Batch download images/media from a gallery URL.
# Usage: dl-gallery.sh URL [OUTPUT_DIR] [EXTRA_ARGS...]
#   Supports 170+ sites: Pixiv, Twitter, Reddit, Instagram, DeviantArt, Danbooru, etc.
#   Extra args are passed through to gallery-dl (e.g. --range 1-5, --filter, --write-metadata)
set -e

URL="${1:?Usage: dl-gallery.sh URL [OUTPUT_DIR] [EXTRA_ARGS...]}"
OUTPUT_DIR="${2:-./gallery-dl}"
shift 2 2>/dev/null || shift $#

mkdir -p "$OUTPUT_DIR"

gallery-dl \
    -d "$OUTPUT_DIR" \
    "$@" \
    "$URL"
```

### scripts/dl-subtitle.sh

```shell
#!/usr/bin/env bash
# Download subtitles for a video.
# Usage: dl-subtitle.sh VIDEO_URL_OR_QUERY [LANG] [OUTPUT_DIR]
#   LANG: en (default), zh, ja, ko, etc. Use comma-separated for multiple: "en,zh"
#   For URLs: downloads embedded subtitles via yt-dlp
#   For search queries: searches OpenSubtitles/SubDL (requires manual step)
set -e

INPUT="${1:?Usage: dl-subtitle.sh VIDEO_URL_OR_QUERY [LANG] [OUTPUT_DIR]}"
LANG="${2:-en}"
OUTPUT_DIR="${3:-.}"

mkdir -p "$OUTPUT_DIR"

# If input looks like a URL, use yt-dlp
if [[ "$INPUT" =~ ^https?:// ]]; then
    echo "→ Downloading subtitles from URL via yt-dlp..."
    yt-dlp \
        --write-subs \
        --write-auto-subs \
        --sub-langs "$LANG" \
        --sub-format "srt/ass/vtt" \
        --skip-download \
        -o "$OUTPUT_DIR/%(title)s.%(ext)s" \
        "$INPUT"
    echo "✓ Subtitles saved to $OUTPUT_DIR"
else
    # For search queries, provide guidance
    echo "→ Search for subtitles manually:"
    echo "  SubDL:          https://subdl.com/search?query=$(echo "$INPUT" | sed 's/ /+/g')"
    echo "  OpenSubtitles:  https://www.opensubtitles.com/en/search-all/q-$(echo "$INPUT" | sed 's/ /-/g')"
    echo "  射手网(中文):    https://assrt.net/sub/?searchword=$(echo "$INPUT" | sed 's/ /+/g')"
    echo "  字幕库:          https://zimuku.org/search?q=$(echo "$INPUT" | sed 's/ /+/g')"
fi
```

### scripts/dl-torrent.sh

```shell
#!/usr/bin/env bash
# Download from a torrent file or magnet link via aria2.
# Usage: dl-torrent.sh MAGNET_OR_TORRENT [OUTPUT_DIR]
set -e

INPUT="${1:?Usage: dl-torrent.sh MAGNET_OR_TORRENT [OUTPUT_DIR]}"
OUTPUT_DIR="${2:-.}"

mkdir -p "$OUTPUT_DIR"

aria2c \
    -d "$OUTPUT_DIR" \
    --seed-time=0 \
    --max-connection-per-server=16 \
    --split=16 \
    --bt-max-peers=100 \
    --bt-tracker-connect-timeout=10 \
    --bt-tracker-timeout=10 \
    --console-log-level=notice \
    "$INPUT"
```

### scripts/dl-video.sh

```shell
#!/usr/bin/env bash
# Download video from URL.
# Usage: dl-video.sh URL [QUALITY] [OUTPUT_DIR]
#   QUALITY: best (default), 2160, 1080, 720, 480
#   OUTPUT_DIR: directory to save to (default: current dir)
#   Output: MP4 (H.264/H.265 + AAC) for maximum compatibility
#   Auto-detects Bilibili and uses browser cookies when needed.
set -e

URL="${1:?Usage: dl-video.sh URL [QUALITY] [OUTPUT_DIR]}"
QUALITY="${2:-best}"
OUTPUT_DIR="${3:-.}"

mkdir -p "$OUTPUT_DIR"

# Prefer H.264/H.265 video + AAC audio for universal playback (QuickTime, iOS, browsers).
# AV1/VP9/Opus won't play on macOS QuickTime. Fallback to any format if preferred codecs unavailable.
case "$QUALITY" in
    best)   FORMAT="bv[vcodec~='^(avc|hev)'][ext=mp4]+ba[acodec~='^(mp4a)'][ext=m4a]/bv[ext=mp4]+ba[ext=m4a]/bv*+ba/b" ;;
    2160)   FORMAT="bv[height<=2160][vcodec~='^(avc|hev)'][ext=mp4]+ba[acodec~='^(mp4a)'][ext=m4a]/bv[height<=2160][ext=mp4]+ba[ext=m4a]/bv[height<=2160]+ba/b" ;;
    1080)   FORMAT="bv[height<=1080][vcodec~='^(avc|hev)'][ext=mp4]+ba[acodec~='^(mp4a)'][ext=m4a]/bv[height<=1080][ext=mp4]+ba[ext=m4a]/bv[height<=1080]+ba/b" ;;
    720)    FORMAT="bv[height<=720][vcodec~='^(avc|hev)'][ext=mp4]+ba[acodec~='^(mp4a)'][ext=m4a]/bv[height<=720][ext=mp4]+ba[ext=m4a]/bv[height<=720]+ba/b" ;;
    480)    FORMAT="bv[height<=480][vcodec~='^(avc|hev)'][ext=mp4]+ba[acodec~='^(mp4a)'][ext=m4a]/bv[height<=480][ext=mp4]+ba[ext=m4a]/bv[height<=480]+ba/b" ;;
    *)      FORMAT="$QUALITY" ;;  # allow raw format string
esac

EXTRA_ARGS=()

# Auto-detect sites that require browser cookies
if [[ "$URL" =~ bilibili\.com|b23\.tv ]]; then
    # Bilibili returns HTTP 412 without cookies. Try Chrome first, then Firefox.
    for browser in chrome firefox edge; do
        if yt-dlp --cookies-from-browser "$browser" -j "$URL" &>/dev/null; then
            EXTRA_ARGS+=(--cookies-from-browser "$browser")
            break
        fi
    done
    if [[ ${#EXTRA_ARGS[@]} -eq 0 ]]; then
        echo "⚠ Bilibili requires login cookies. Log in via Chrome/Firefox first." >&2
        echo "  Or export cookies: yt-dlp --cookies cookies.txt ..." >&2
    fi
fi

yt-dlp \
    -f "$FORMAT" \
    --merge-output-format mp4 \
    --embed-metadata \
    --embed-thumbnail \
    --write-subs --sub-langs "en,zh" \
    "${EXTRA_ARGS[@]}" \
    -o "$OUTPUT_DIR/%(title)s.%(ext)s" \
    "$URL"
```

### scripts/install-toolkit.sh

```shell
#!/usr/bin/env bash
# Install all download tools. Safe to re-run (skips already installed).
set -e

echo "=== Download Anything — Toolkit Installer ==="

# Detect OS
if [[ "$(uname)" == "Darwin" ]]; then
    PKG="brew"
    if ! command -v brew &>/dev/null; then
        echo "Error: Homebrew not found. Install from https://brew.sh" && exit 1
    fi
elif command -v apt-get &>/dev/null; then
    PKG="apt"
elif command -v dnf &>/dev/null; then
    PKG="dnf"
else
    echo "Error: No supported package manager found (brew/apt/dnf)" && exit 1
fi

install_brew() {
    for pkg in "$@"; do
        if brew list "$pkg" &>/dev/null; then
            echo "✓ $pkg (already installed)"
        else
            echo "→ Installing $pkg..."
            brew install "$pkg"
        fi
    done
}

install_pip() {
    for pkg in "$@"; do
        if pip3 show "$pkg" &>/dev/null; then
            echo "✓ $pkg (already installed)"
        else
            echo "→ Installing $pkg..."
            pip3 install "$pkg"
        fi
    done
}

install_npm() {
    for pkg in "$@"; do
        if npm list -g "$pkg" &>/dev/null 2>&1; then
            echo "✓ $pkg (already installed)"
        else
            echo "→ Installing $pkg..."
            npm install -g "$pkg"
        fi
    done
}

if [[ "$PKG" == "brew" ]]; then
    install_brew yt-dlp aria2 wget ffmpeg jq
    install_pip gallery-dl spotdl
else
    echo "→ Linux detected, using pip for most tools"
    install_pip yt-dlp gallery-dl spotdl
    if [[ "$PKG" == "apt" ]]; then
        sudo apt-get install -y aria2 wget ffmpeg jq 2>/dev/null || true
    elif [[ "$PKG" == "dnf" ]]; then
        sudo dnf install -y aria2 wget ffmpeg jq 2>/dev/null || true
    fi
fi

# Optional: webtorrent-cli (requires Node.js)
if command -v npm &>/dev/null; then
    install_npm webtorrent-cli
else
    echo "⊘ npm not found, skipping webtorrent-cli (optional)"
fi

echo ""
echo "=== Installed Tools ==="
for cmd in yt-dlp aria2c gallery-dl spotdl wget curl ffmpeg jq; do
    if command -v "$cmd" &>/dev/null; then
        echo "  ✓ $cmd"
    else
        echo "  ✗ $cmd (not found)"
    fi
done
echo "=== Done ==="
```

