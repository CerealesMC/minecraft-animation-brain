"""Find public leads. No media is requested. Remote text is untrusted metadata."""
from __future__ import annotations

import html
import ipaddress
import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit, urlunsplit, parse_qs
from urllib.request import Request, HTTPRedirectHandler, build_opener

AGENT = "MinecraftAnimationBrain/1.0 (https://github.com/CerealesMC/minecraft-animation-brain)"
ENDPOINTS = {
    "peertube": "https://sepiasearch.org/api/v1/search/videos",
    "openverse": "https://api.openverse.org/v1/images/",
    "youtube": "https://www.googleapis.com/youtube/v3/search",
}


def plain(value, size=175):
    text = re.sub(r"<[^>]*>", "", html.unescape(str(value or "")))
    text = re.sub(r"[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]", " ", text)
    return " ".join(text.split())[:size]


def public_link(value):
    """Keep source page links, strip tracking, fragments and private share tokens."""
    raw = str(value or "").strip()
    if not raw or len(raw) > 1600 or re.search(r"[\s<>\\\x00-\x1f\x7f]", raw):
        return ""
    try:
        p = urlsplit(raw)
        host = p.hostname or ""
        if (p.scheme != "https" or not p.netloc or p.username is not None
                or p.password is not None or p.port not in (None, 443) or "." not in host
                or host.endswith((".internal", ".local", ".localhost", ".invalid"))
                or not re.fullmatch(r"[a-z0-9.-]+", host)):
            return ""
        try:
            if not ipaddress.ip_address(host).is_global:
                return ""
        except ValueError:
            pass
        query = parse_qs(p.query)
        keep = {}
        if host in ("www.youtube.com", "youtube.com", "m.youtube.com") and p.path == "/watch":
            code = query.get("v", [""])[0]
            if not re.fullmatch(r"[A-Za-z0-9_-]{11}", code):
                return ""
            keep["v"] = code
        elif host in ("www.flickr.com", "flickr.com") and p.path.startswith("/photos/"):
            pass
        elif "id" in query and re.fullmatch(r"[1-9][0-9]{0,14}", query["id"][0]):
            keep["id"] = query["id"][0]
        return urlunsplit(("https", host, p.path or "/", urlencode(keep), ""))
    except (ValueError, UnicodeError):
        return ""


def safe_query(value):
    q = " ".join(value.split())
    if (not 2 <= len(q) <= 130 or re.search(
            r"(?i)(?:https?://|[@\\/?&=:]|~|\.\.|token|api[_ -]?key|gh[pors]_|[\w-]{35,})", q)):
        raise ValueError("Use 2–130 generic search characters. Leave out links, keys, handles and paths.")
    return q


def links(q):
    q = safe_query(q)
    return {
        "video": "https://www.youtube.com/results?" + urlencode({"search_query": q}),
        "motion": "https://sepiasearch.org/search?" + urlencode({"search": q}),
        "still": "https://openverse.org/search/image?" + urlencode({"q": q}),
    }


class NoForward(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch(provider, query, limit):
    q = safe_query(query)
    if provider not in ENDPOINTS or not 1 <= limit <= 8:
        raise ValueError("Choose a supported source and 1–8 results.")
    headers = {"User-Agent": AGENT, "Accept": "application/json"}
    if provider == "peertube":
        params = dict(search=q, count=limit, nsfw="false")
    elif provider == "openverse":
        params = dict(q=q, page_size=limit, mature="false")
    else:
        token = os.environ.get("YOUTUBE_API_KEY", "").strip()
        if not token or re.search(r"[\s\r\n]", token):
            raise ValueError("Set YOUTUBE_API_KEY for YouTube or use the search links without a key.")
        params = dict(part="snippet", type="video", q=q, maxResults=limit, safeSearch="strict")
        headers["X-Goog-Api-Key"] = token
    req = Request(ENDPOINTS[provider] + "?" + urlencode(params), headers=headers)
    try:
        with build_opener(NoForward()).open(req, timeout=12) as resp:
            data = resp.read(2_000_001)
            if len(data) > 2_000_000:
                raise ValueError("Response is too large.")
            result = json.loads(data)
    except HTTPError as e:
        raise ValueError(f"{provider} returned HTTP {e.code}. Use the search links or try later.") from None
    except (URLError, OSError, ValueError):
        raise ValueError(f"{provider} could not be read. Use the search links or try later.") from None
    return normalize(provider, result, limit)


def normalize(provider, data, limit):
    collection = {"peertube": "data", "openverse": "results", "youtube": "items"}[provider]
    if not isinstance(data, dict) or not isinstance(data.get(collection), list):
        raise ValueError(f"{provider} did not return a result list.")
    results, seen = [], set()
    for item in data[collection][:25]:
        if not isinstance(item, dict):
            continue
        try:
            if provider == "peertube":
                if item.get("nsfw") is not False:
                    continue
                url, title = item["url"], item["name"]
                author = (item.get("channel") or {}).get("displayName")
            elif provider == "openverse":
                if item.get("mature"):
                    continue
                url, title = item["foreign_landing_url"], item.get("title") or "Still"
                author = item.get("creator")
            else:
                code = item["id"]["videoId"]
                if not isinstance(code, str) or not re.fullmatch(r"[A-Za-z0-9_-]{11}", code):
                    continue
                url = "https://www.youtube.com/watch?v=" + code
                title = item["snippet"]["title"]
                author = item["snippet"]["channelTitle"]
        except (TypeError, KeyError, AttributeError):
            continue
        link = public_link(url)
        if not link or link in seen or not plain(title):
            continue
        seen.add(link)
        results.append(dict(source=provider, title=plain(title), uploader=plain(author) or "Unknown",
                            page=link, status="unreviewed", medium="still" if provider == "openverse" else "video"))
        if len(results) >= limit:
            break
    return results
