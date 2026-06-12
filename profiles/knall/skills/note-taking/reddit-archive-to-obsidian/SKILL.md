---
name: reddit-archive-to-obsidian
description: Process a reddit-obsidian archive dump — fetch full post/comment content via Reddit API, download media, and build social network analysis from comment threads.
---

# Reddit Archive Dump → Obsidian Flesher

## Use When
Processing a Reddit archive exported to markdown files (e.g., reddit-obsidian format) and need to:
- Fetch full post content from Reddit's public API
- Download and embed images/gifs/videos from posts
- Build social network analysis from comment threads (who you reply to, who's in the same posts as you)

## Prerequisites
```bash
pip install requests
```

## Key Reddit API Patterns

### 1. Fetch a post + full comment tree
```python
import requests, html
S = requests.Session()
S.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
url = "https://www.reddit.com/r/subreddit/comments/POSTID/title/.json"
r = S.get(url, timeout=20)
data = r.json()
# data[0] = post listing, data[1] = comment listing (includes nested replies)
post = data[0]["data"]["children"][0]["data"]
comments_raw = data[1]["data"]["children"]
```

### 2. Walk nested comment tree
```python
def walk_comment_tree(listing, depth=0):
    comments = []
    for item in listing:
        if item.get("kind") == "t1":
            d = item["data"]
            comments.append({
                "id": d["id"], "author": d["author"],
                "body": html.unescape(d["body"]),  # decode HTML entities
                "depth": depth, "score": d["score"],
                "parent_id": d["parent_id"],  # e.g. "t1_djmuzfv"
                "is_op": d.get("is_submitter", False),
                "replies": d["replies"],
            })
            replies = d["replies"]
            if isinstance(replies, list):
                comments.extend(walk_comment_tree(replies, depth+1))
            elif isinstance(replies, dict):
                children = replies.get("data",{}).get("children",[])
                comments.extend(walk_comment_tree(children, depth+1))
    return comments

all_comments = walk_comment_tree(comments_raw)
```

### 3. Extract media URLs from post data
```python
# Direct image/video (post_hint tells you which)
post_hint = post_data.get("post_hint", "")  # "image", "hosted:video"
url = post_data.get("url", "")  # direct media URL

# Gallery posts (multiple images) — stored in media_metadata dict, NOT in url field
media_metadata = post_data.get("media_metadata", {})
for media_id, meta in media_metadata.items():
    if meta.get("status") == "valid":
        e = meta.get("e", "")
        if e == "Image":
            for size in ("o", "m", ""):  # o=original, m=medium
                if size in meta.get("s", {}):
                    img_url = meta["s"][size].get("u","").split("?")[0]
                    break
        elif e == "AnimatedImage":
            gif_url = meta.get("gif", {}).get("u","")  # or meta["mp4"]["u"]

# Reddit-hosted video
video_url = post_data.get("media", {}).get("reddit_video", {}).get("fallback_url", "")

# Cross-post media
crosspost = post_data.get("crosspost_parent_list", [])
```

### 4. Extract post URL from comment permalink
```python
# permalink: https://www.reddit.com/r/sub/comments/POSTID/title/COMMENTID/
parts = permalink.rstrip("/").split("/")
idx = parts.index("comments")
post_url = "/".join(parts[:idx+3]) + "/"      # strip comment ID
comment_id = parts[-1]
```

### 5. Handle parent/reply relationship
```python
parent_id = my_comment.get("parent_id", "")  # e.g. "t1_djmuzfv"
if parent_id.startswith("t1_"):
    parent_id = parent_id[3:]  # strip "t1_" prefix
reply_target = next((c["author"] for c in all_comments if c["id"] == parent_id), None)
```

## Reddit-obsidian Archive Structure
```
reddit-obsidian/
  posts/              ← user's own posts (18 files)
  comments/           ← user's comments (3484 files) — often malformed filenames
  saved_posts/        ← saved posts (2464 files)
  saved_comments/     ← saved comments (561 files)
  index.md
```

**Important:** `comments/` and `saved_comments/` contain DIFFERENT files — must combine and deduplicate by `(post_url, comment_id)` tuple before processing.

## Known Data Issues
- Deleted/removed posts return empty body from API (handle `post_data.get("removed")`)
- Some comment filenames in `comments/` contain embedded Reddit image URLs (corrupted frontmatter) — check for valid permalinks before processing
- `subreddit: unknown` in frontmatter usually means filename was parsed from a broken URL
- Reddit API returns empty 200 response for some very old or shadow-removed posts — catch `JSONDecodeError`
- Rate limit: add `time.sleep(0.4)` between requests
- Reddit username must be known/guessed for social network analysis

## Scripts

### fetch_reddit_posts.py
Fleshes saved posts. Reads skeleton .md files → fetches Reddit API → downloads media to `saved_posts/media/` → overwrites .md with enriched content including embedded images.

### fetch_reddit_comments.py
Fleshes comment files + builds social network. Groups by post URL (one API call per post) → writes enriched .md per comment → generates:
- `_interaction_index.md` — who you've replied to more than once
- `_social_network.md` — everyone in the same posts as you
- `_subreddits.md` — activity breakdown by subreddit

## Running
```bash
# Flesh saved posts
cd C:\Users\Mike\reddit-obsidian
python fetch_reddit_posts.py

# Flesh comments + build social network
cd C:\Users\Mike\reddit-obsidian\comments
python fetch_reddit_comments.py
```
