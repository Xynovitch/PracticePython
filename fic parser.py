#!/usr/bin/env python3
"""
fic_aggregator_with_forums.py

Extends the earlier aggregator with:
 - WattpadScraper (best-effort)
 - ForumScraper (SpaceBattles / SufficientVelocity / other CreativeWriting forums)

Usage:
    python fic_aggregator_with_forums.py

Dependencies:
    pip install requests beautifulsoup4 feedparser tldextract
"""

!pip install requests beautifulsoup4 feedparser tldextract

import requests
import sqlite3
import time
import math
import logging
import feedparser
import datetime
import os
import re
from bs4 import BeautifulSoup
from urllib.parse import urlencode, urljoin, urlparse, quote_plus
import urllib.robotparser
import csv
import tldextract

# -------------------------
# Configuration - edit me
# -------------------------
CONFIG = {
    "fandoms": ["Naruto", "Fate", "Re:Zero", "My Teen Romantic Comedy SNAFU", "Toaru", "SI"],  # primary fandom keywords to filter for
    "min_wordcount": 500,
    "exclude_authors": [],
    "sites_to_run": ["ao3", "ffnet", "wattpad", "forums"],  # include 'wattpad' and 'forums' now
    "storage_path": "fics.db",
    "rate_limit_seconds": 1.0,  # polite delay between requests
    "weights": {
        "popularity": 0.6,
        "recency": 0.3,
        "wordcount": 0.1
    },
    "recency_decay_days": 7.0,
    "results_per_period": 25,

    # New / scraper-specific config:
    "wattpad_queries": ["Naruto", "Fate", "Re:Zero", "SI"],   # arbitrary search queries for Wattpad
    # forum base pages to crawl (give the forum listing URLs for Creative Writing subforums)
    "forum_list_pages": [
        # Example placeholders — replace with actual forum listing pages for Creative Writing:
        # "https://forums.spacebattles.com/forums/creative-writing.12/",
        # "https://forums.sufficientvelocity.com/forums/creative-writing.123/",
    ],
    # domains considered as external story hosts (used by ForumScraper)
    "story_host_domains": ["archiveofourown.org", "fanfiction.net", "wattpad.com", "fictionpress.com"],
    # additional keywords/tags you can add at runtime (script will check these too)
    "extra_queries": [],
}


# -------------------------
# Logging
# -------------------------
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


# -------------------------
# Utilities
# -------------------------
def polite_get(session, url, headers=None, timeout=15):
    """Polite GET that respects a simple rate limit"""
    logging.debug(f"GET {url}")
    time.sleep(CONFIG["rate_limit_seconds"])
    return session.get(url, headers=headers or {"User-Agent": "fic-aggregator-bot/0.1"}, timeout=timeout)


def check_allowed_by_robots(any_url, user_agent="*"):
    """Check robots.txt permission for a URL"""
    parsed = urlparse(any_url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    rp = urllib.robotparser.RobotFileParser()
    try:
        rp.set_url(robots_url)
        rp.read()
        allowed = rp.can_fetch(user_agent, any_url)
        logging.debug(f"Robots check for {any_url}: {allowed}")
        return allowed
    except Exception as e:
        logging.warning(f"Couldn't fetch robots.txt {robots_url}: {e}")
        # If robots unreachable, default to False to be safe
        return False


def get_domain(url):
    """Return normalized domain (e.g., archiveofourown.org)"""
    try:
        ext = tldextract.extract(url)
        if not ext.domain:
            return urlparse(url).netloc
        domain = ext.domain + (("." + ext.suffix) if ext.suffix else "")
        return domain
    except Exception:
        return urlparse(url).netloc


# -------------------------
# Storage (same as before)
# -------------------------
class Storage:
    def __init__(self, path="fics.db"):
        self.conn = sqlite3.connect(path)
        self._init_tables()

    def _init_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS stories (
                url TEXT PRIMARY KEY,
                site TEXT,
                title TEXT,
                author TEXT,
                fandoms TEXT,
                tags TEXT,
                word_count INTEGER,
                published TEXT,
                updated TEXT,
                reviews INTEGER,
                favorites INTEGER,
                kudos INTEGER,
                follows INTEGER,
                mentions INTEGER,
                last_seen TEXT
            )
        """)
        self.conn.commit()

    def upsert_story(self, story):
        cur = self.conn.cursor()
        cur.execute("""
            INSERT INTO stories (url, site, title, author, fandoms, tags, word_count, published, updated,
                                 reviews, favorites, kudos, follows, mentions, last_seen)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(url) DO UPDATE SET
                site=excluded.site,
                title=excluded.title,
                author=excluded.author,
                fandoms=excluded.fandoms,
                tags=excluded.tags,
                word_count=excluded.word_count,
                published=excluded.published,
                updated=excluded.updated,
                reviews=excluded.reviews,
                favorites=excluded.favorites,
                kudos=excluded.kudos,
                follows=excluded.follows,
                mentions=excluded.mentions,
                last_seen=excluded.last_seen
        """, (
            story.get("url"),
            story.get("site"),
            story.get("title"),
            story.get("author"),
            ",".join(story.get("fandoms") or []),
            ",".join(story.get("tags") or []),
            story.get("word_count"),
            story.get("published").isoformat() if story.get("published") else None,
            story.get("updated").isoformat() if story.get("updated") else None,
            story.get("reviews"),
            story.get("favorites"),
            story.get("kudos"),
            story.get("follows"),
            story.get("mentions"),
            datetime.datetime.utcnow().isoformat()
        ))
        self.conn.commit()

    def all_stories(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM stories")
        cols = [d[0] for d in cur.description]
        rows = [dict(zip(cols, r)) for r in cur.fetchall()]
        return rows


# -------------------------
# Base Scraper (same contract)
# -------------------------
class BaseScraper:
    site_name = "base"
    def __init__(self, session=None):
        self.session = session or requests.Session()
    def fetch_stories(self):
        raise NotImplementedError


# -------------------------
# AO3 and FFNet scrapers (kept simple here; you can reuse the ones you had)
# -------------------------
class AO3Scraper(BaseScraper):
    site_name = "ao3"
    rss_base = "https://archiveofourown.org/tags/{tag}/works.atom"
    def __init__(self, tags, session=None):
        super().__init__(session=session)
        self.tags = tags
    def fetch_stories(self):
        results = []
        for tag in self.tags + CONFIG.get("extra_queries", []):
            tag_q = quote_plus(tag)
            rss_url = f"https://archiveofourown.org/tags/{tag_q}/works.atom"
            if not check_allowed_by_robots(rss_url):
                logging.warning(f"Robots prevents fetching {rss_url}, skipping")
                continue
            try:
                feed = feedparser.parse(rss_url)
                for entry in feed.entries:
                    url = entry.get("link")
                    if not url:
                        continue
                    # Simple entry-to-record: rely on AO3 page fetch later if needed
                    results.append({
                        "url": url,
                        "site": "ao3",
                        "title": entry.get("title"),
                        "author": entry.get("author"),
                        "fandoms": [tag],
                        "tags": [t.term for t in (entry.get("tags") or [])] if entry.get("tags") else [],
                        "word_count": None,
                        "published": None,
                        "updated": None,
                        "reviews": 0, "favorites": 0, "kudos": 0,"follows":0,"mentions":0
                    })
            except Exception as e:
                logging.exception(f"AO3 feed error for {tag}: {e}")
        logging.info(f"AO3Scraper: collected {len(results)} items")
        return results


class FFNetScraper(BaseScraper):
    site_name = "fanfiction.net"
    search_base = "https://www.fanfiction.net/search.php"
    def __init__(self, queries, session=None):
        super().__init__(session=session)
        self.queries = queries
    def fetch_stories(self):
        results = []
        for q in self.queries + CONFIG.get("extra_queries", []):
            params = {"keywords": q}
            url = f"{self.search_base}?{urlencode(params)}"
            if not check_allowed_by_robots(url):
                logging.warning(f"Robots prevents fetching {url}, skipping")
                continue
            try:
                r = polite_get(self.session, url)
                if r.status_code != 200:
                    logging.warning(f"FFNet search returned {r.status_code} for {url}")
                    continue
                soup = BeautifulSoup(r.text, "html.parser")
                for a in soup.select("a.stitle"):
                    href = a.get("href")
                    if not href:
                        continue
                    full = urljoin("https://www.fanfiction.net", href)
                    results.append({
                        "url": full,
                        "site": "fanfiction.net",
                        "title": a.text.strip(),
                        "author": None,
                        "fandoms": [q],
                        "tags": [],
                        "word_count": None,
                        "published": None, "updated": None,
                        "reviews": 0, "favorites": 0, "kudos": 0, "follows": 0, "mentions": 0
                    })
            except Exception as e:
                logging.exception(f"FFNet search error for {q}: {e}")
        logging.info(f"FFNetScraper: collected {len(results)} items")
        return results


# -------------------------
# WattpadScraper (best-effort)
# -------------------------
class WattpadScraper(BaseScraper):
    site_name = "wattpad"
    # Wattpad has no stable open HTML for search that is guaranteed; this is a best-effort approach.
    # If this returns empty results for you, switch to using Selenium/Playwright to render JS pages or
    # use an authenticated API.
    def __init__(self, queries, session=None):
        super().__init__(session=session)
        self.queries = queries

    def fetch_stories(self):
        results = []
        for q in (self.queries + CONFIG.get("extra_queries", [])):
            # Try a simple search page that sometimes returns usable markup
            search_url = f"https://www.wattpad.com/search/{quote_plus(q)}"
            logging.info(f"WattpadScraper: searching {search_url}")
            if not check_allowed_by_robots(search_url):
                logging.warning(f"Robots prohibits {search_url}, skipping")
                continue
            try:
                r = polite_get(self.session, search_url)
                if r.status_code != 200:
                    logging.warning(f"Wattpad search returned {r.status_code} for {search_url}")
                    continue
                soup = BeautifulSoup(r.text, "html.parser")
                # Search results on Wattpad are often embedded in JS; try to find links with /story/ or /read/
                anchors = soup.select("a[href]")
                for a in anchors:
                    href = a["href"]
                    if "/story/" in href or "/read/" in href or "/user/" in href:
                        full = urljoin("https://www.wattpad.com", href)
                        title = a.get("title") or a.text.strip()
                        if not title:
                            title = None
                        results.append({
                            "url": full,
                            "site": "wattpad",
                            "title": title,
                            "author": None,
                            "fandoms": [q],
                            "tags": [],
                            "word_count": None,
                            "published": None, "updated": None,
                            "reviews": 0, "favorites": 0, "kudos": 0, "follows": 0, "mentions": 0
                        })
                # If results empty: try lightweight API-ish endpoint (may be rate-limited)
                if not results:
                    api_try = f"https://www.wattpad.com/v4/stories?query={quote_plus(q)}&limit=20"
                    try:
                        r2 = polite_get(self.session, api_try)
                        if r2.status_code == 200 and r2.text:
                            # API returns JSON; attempt parse
                            import json
                            j = json.loads(r2.text)
                            for s in (j.get("stories") or []):
                                results.append({
                                    "url": s.get("url") or f"https://www.wattpad.com/story/{s.get('id')}",
                                    "site": "wattpad",
                                    "title": s.get("title"),
                                    "author": s.get("user", {}).get("username"),
                                    "fandoms": [q],
                                    "tags": s.get("tags") or [],
                                    "word_count": s.get("word_count"),
                                    "published": None, "updated": None,
                                    "reviews": s.get("comments_count") or 0,
                                    "favorites": s.get("votes") or 0,
                                    "kudos": 0, "follows": 0, "mentions": 0
                                })
                    except Exception:
                        logging.debug("Wattpad API fallback failed or blocked")
            except Exception as e:
                logging.exception(f"Wattpad search error for {q}: {e}")
        logging.info(f"WattpadScraper: collected {len(results)} story candidates")
        # dedupe by url
        unique = {}
        for r in results:
            unique[r["url"]] = r
        return list(unique.values())


# -------------------------
# ForumScraper for SpaceBattles / SufficientVelocity / custom sites
# -------------------------
class ForumScraper(BaseScraper):
    """
    ForumScraper expects a list of forum list pages (thread list / subforum pages).
    Strategy:
      1. Crawl each forum list page and collect thread links (anchor tags that look like threads)
      2. For each thread, fetch the thread page, find any external links to known story hosts (AO3/FFN/Wattpad/etc.)
      3. For each external link found, create a 'story' record with 'mentions' = number of times that link appears across posts in that thread.
    """
    site_name = "forum"
    def __init__(self, forum_list_pages, session=None):
        super().__init__(session=session)
        self.forum_list_pages = forum_list_pages

    def fetch_stories(self):
        results = []
        hosts = set(CONFIG.get("story_host_domains", []))
        session = self.session
        for list_page in self.forum_list_pages:
            logging.info(f"ForumScraper: crawling forum list page {list_page}")
            if not check_allowed_by_robots(list_page):
                logging.warning(f"Robots forbids {list_page}, skipping")
                continue
            try:
                r = polite_get(session, list_page)
                if r.status_code != 200:
                    logging.warning(f"Forum list page {list_page} returned {r.status_code}")
                    continue
                soup = BeautifulSoup(r.text, "html.parser")
                # Heuristic: thread links often have '/threads/' in href or are within elements with 'threadtitle' classes.
                thread_anchors = []
                for a in soup.select("a[href]"):
                    href = a["href"]
                    if "thread" in href.lower() or "/threads/" in href.lower() or "/topic/" in href.lower():
                        full = urljoin(list_page, href)
                        thread_anchors.append((full, a.text.strip()))
                logging.info(f"Found {len(thread_anchors)} candidate threads on list page")
                # Limit how many threads we fetch per forum to be polite
                for thread_url, thread_title in thread_anchors[:60]:
                    try:
                        if not check_allowed_by_robots(thread_url):
                            logging.debug(f"Robots forbids {thread_url}, skipping")
                            continue
                        tr = polite_get(session, thread_url)
                        if tr.status_code != 200:
                            continue
                        tsoup = BeautifulSoup(tr.text, "html.parser")
                        # find thread starter / author where possible
                        # Heuristic: look for first post and author element
                        author = None
                        # many forums mark post users in elements with class 'username' or 'poster' etc.
                        author_tag = tsoup.find(lambda tag: tag.name == "a" and ('user' in (tag.get('class') or []) or 'username' in (tag.get('class') or [])))
                        if author_tag:
                            author = author_tag.text.strip()
                        # collect all external links on the page
                        anchors = tsoup.select("a[href]")
                        link_counts = {}
                        for a in anchors:
                            href = a.get("href")
                            if not href:
                                continue
                            # ignore internal forum anchors
                            href_parsed = urljoin(thread_url, href)
                            domain = get_domain(href_parsed)
                            # consider as story if domain matches one of known hosts OR anchor text/URL contains 'fanfiction' or 'ao3'
                            if domain in hosts or re.search(r"(fanfiction|archiveofourown|ao3|wattpad|fanfiction\.net|fic)", href_parsed, re.I):
                                # normalize link (strip params/tracking)
                                normalized = href_parsed.split('?')[0].split('#')[0]
                                link_counts[normalized] = link_counts.get(normalized, 0) + 1
                        logging.debug(f"Thread {thread_url} has {len(link_counts)} external story links")
                        for link, cnt in link_counts.items():
                            link_domain = get_domain(link)
                            # try to derive title from anchor text (search all anchor tags that equal this link)
                            title_guess = None
                            for a in anchors:
                                if a.get("href") and urljoin(thread_url, a.get("href")).split('?')[0].split('#')[0] == link:
                                    text = (a.text or "").strip()
                                    if text:
                                        title_guess = text
                                        break
                            if not title_guess:
                                title_guess = thread_title or link
                            # attempt to infer fandoms from thread title / link path and from CONFIG fandoms
                            fandoms = []
                            thread_title_l = (thread_title or "").lower()
                            for f in CONFIG.get("fandoms", []) + CONFIG.get("extra_queries", []):
                                if f.lower() in thread_title_l or f.lower() in (title_guess or "").lower():
                                    fandoms.append(f)
                            # if none found, tag with generic 'CreativeWriting'
                            if not fandoms:
                                fandoms = ["CreativeWriting"]
                            story = {
                                "url": link,
                                "site": link_domain,
                                "title": title_guess,
                                "author": author,
                                "fandoms": fandoms,
                                "tags": [thread_title] if thread_title else [],
                                "word_count": None,
                                "published": None,
                                "updated": None,
                                "reviews": 0, "favorites": 0, "kudos": 0, "follows": 0,
                                "mentions": cnt
                            }
                            results.append(story)
                    except Exception as e:
                        logging.exception(f"Error processing thread {thread_url}: {e}")
            except Exception as e:
                logging.exception(f"Error crawling forum list page {list_page}: {e}")
        # dedupe by url (aggregate mentions if same link found in multiple threads/pages)
        agg = {}
        for r in results:
            u = r["url"]
            if u not in agg:
                agg[u] = r
            else:
                agg[u]["mentions"] = agg[u].get("mentions", 0) + r.get("mentions", 0)
        out = list(agg.values())
        logging.info(f"ForumScraper: discovered {len(out)} unique external story links")
        return out


# -------------------------
# Normalization, filtering, ranking (same as before, slightly simplified)
# -------------------------
def normalize_metrics(items):
    pop_fields = ["reviews", "favorites", "kudos", "follows", "mentions"]
    # maxima
    maxima = {}
    for f in pop_fields + ["word_count"]:
        maxima[f] = max((abs(item.get(f) or 0) for item in items), default=1)
    # compute pop raw
    for item in items:
        pop_raw = 0.0
        for f in pop_fields:
            v = max(0, item.get(f) or 0)
            pop_raw += math.log1p(v)
        item["_pop_raw"] = pop_raw
    max_pop_raw = max((i["_pop_raw"] for i in items), default=1.0)
    for item in items:
        item["pop_score"] = (item["_pop_raw"] / max_pop_raw) if max_pop_raw > 0 else 0.0
    now = datetime.datetime.utcnow()
    decay = CONFIG.get("recency_decay_days", 7.0)
    for item in items:
        updated = item.get("updated") or item.get("published")
        if isinstance(updated, str):
            try:
                updated = datetime.datetime.fromisoformat(updated)
            except:
                updated = None
        if updated:
            days = (now - updated).total_seconds() / 86400.0
            item["recency_days"] = days
            item["recency_score"] = math.exp(-days / decay)
        else:
            item["recency_days"] = float("inf")
            item["recency_score"] = 0.0
    max_wc = max((max(0, item.get("word_count") or 0) for item in items), default=1)
    for item in items:
        wc = max(0, item.get("word_count") or 0)
        item["wc_score"] = math.log1p(wc) / math.log1p(max_wc) if max_wc > 0 else 0
    w = CONFIG["weights"]
    for item in items:
        item["score"] = (w["popularity"] * item["pop_score"]
                         + w["recency"] * item["recency_score"]
                         + w["wordcount"] * item["wc_score"])
    return items


def filter_items(items):
    out = []
    fandom_filters = [f.lower() for f in CONFIG.get("fandoms", []) + CONFIG.get("extra_queries", [])]
    for it in items:
        if it.get("word_count") is not None and it.get("word_count", 0) < CONFIG["min_wordcount"]:
            continue
        if it.get("author") and it.get("author") in CONFIG["exclude_authors"]:
            continue
        # fandom matching: check explicit fandoms, title, tags
        matched = False
        if not fandom_filters:
            matched = True
        for f in fandom_filters:
            if any(f in (x or "").lower() for x in it.get("fandoms", [])):
                matched = True
                break
            if f in (it.get("title") or "").lower() or any(f in (t or "").lower() for t in it.get("tags", [])):
                matched = True
                break
        if matched:
            out.append(it)
    return out


# -------------------------
# Runner
# -------------------------
def run_once():
    session = requests.Session()
    storage = Storage(CONFIG["storage_path"])
    collected = []

    scrapers = []
    if "ao3" in CONFIG["sites_to_run"]:
        scrapers.append(AO3Scraper(CONFIG.get("fandoms", []), session=session))
    if "ffnet" in CONFIG["sites_to_run"]:
        scrapers.append(FFNetScraper(CONFIG.get("fandoms", []), session=session))
    if "wattpad" in CONFIG["sites_to_run"]:
        scrapers.append(WattpadScraper(CONFIG.get("wattpad_queries", []), session=session))
    if "forums" in CONFIG["sites_to_run"]:
        scrapers.append(ForumScraper(CONFIG.get("forum_list_pages", []), session=session))

    for s in scrapers:
        try:
            stories = s.fetch_stories()
            logging.info(f"Scraper {s.site_name} returned {len(stories)} items")
            for st in stories:
                # sanitize dates when possible
                if st.get("published") and isinstance(st["published"], str):
                    try:
                        st["published"] = datetime.datetime.fromisoformat(st["published"])
                    except:
                        st["published"] = None
                if st.get("updated") and isinstance(st["updated"], str):
                    try:
                        st["updated"] = datetime.datetime.fromisoformat(st["updated"])
                    except:
                        st["updated"] = st.get("published")
                storage.upsert_story(st)
                collected.append(st)
        except Exception as e:
            logging.exception(f"Error running scraper {s.site_name}: {e}")

    # add DB-cached stories to collected if not duplicated
    stored = storage.all_stories()
    url_set = {c["url"] for c in collected}
    for row in stored:
        if row["url"] not in url_set:
            collected.append({
                "url": row["url"],
                "site": row["site"],
                "title": row["title"],
                "author": row["author"],
                "fandoms": row["fandoms"].split(",") if row["fandoms"] else [],
                "tags": row["tags"].split(",") if row["tags"] else [],
                "word_count": row["word_count"] or 0,
                "published": datetime.datetime.fromisoformat(row["published"]) if row["published"] else None,
                "updated": datetime.datetime.fromisoformat(row["updated"]) if row["updated"] else None,
                "reviews": row["reviews"] or 0,
                "favorites": row["favorites"] or 0,
                "kudos": row["kudos"] or 0,
                "follows": row["follows"] or 0,
                "mentions": row["mentions"] or 0,
            })

    logging.info(f"Total items collected: {len(collected)}")
    filtered = filter_items(collected)
    logging.info(f"{len(filtered)} items after filtering")
    normalized = normalize_metrics(filtered)
    normalized.sort(key=lambda x: x.get("score", 0), reverse=True)

    # output top lists per period
    now = datetime.datetime.utcnow()
    periods = {"daily": 1, "weekly": 7, "monthly": 30}
    outputs = {}
    for name, days in periods.items():
        cutoff = now - datetime.timedelta(days=days)
        subset = [i for i in normalized if (i.get("updated") or i.get("published") or now) >= cutoff]
        subset.sort(key=lambda x: x.get("score", 0), reverse=True)
        topk = subset[:CONFIG["results_per_period"]]
        outputs[name] = topk
        csv_fn = f"top_{name}.csv"
        with open(csv_fn, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["score", "title", "author", "site", "url", "word_count", "updated", "pop_score", "recency_score", "wc_score", "mentions"])
            for it in topk:
                writer.writerow([it.get("score"), it.get("title"), it.get("author"), it.get("site"), it.get("url"),
                                 it.get("word_count"), it.get("updated").isoformat() if it.get("updated") else "",
                                 it.get("pop_score"), it.get("recency_score"), it.get("wc_score"), it.get("mentions")])
        logging.info(f"Wrote {csv_fn}")

    # Console summary
    for period in ("daily", "weekly", "monthly"):
        print(f"\nTop {CONFIG['results_per_period']} {period} (sample):")
        for i, it in enumerate(outputs[period][:10], 1):
            print(f"{i}. [{it.get('site')}] {it.get('title')} — {it.get('author')} — score={it.get('score'):.3f} — mentions={it.get('mentions')} — {it.get('url')}")
    return outputs


if __name__ == "__main__":
    # Example: populate CONFIG forum_list_pages with actual Creative Writing forum listing pages before running.
    print("Starting aggregator (forums & wattpad enabled). Edit CONFIG if needed.")
    run_once()
