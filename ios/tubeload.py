#!/usr/bin/env python3
"""TubeLoad for iPhone (runs in the free a-Shell app).

Same features as the Android app: YouTube, TikTok, Instagram, Facebook (and everything
yt-dlp supports), video up to 4K, music as MP3 320/192/128 kbps or original M4A,
English / Georgian.

YouTube needs a JavaScript runtime and PO tokens. On a-Shell both come from the
yt-dlp-ios project (https://github.com/yousif-toama/yt-dlp-ios), which install.sh clones
next to this script; it uses a-Shell's built-in JavaScriptCore (`jsc`).

Usage:
    tubeload                     link from the clipboard (or asks for one), then a menu
    tubeload URL                 same, with this link
    tubeload URL --audio mp3-320 no questions (also: mp3-192, mp3-128, m4a)
    tubeload URL --video 1080    no questions (any height, or "best")
    tubeload --lang ka           switch to Georgian (en = English)
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

VERSION = "1.2.0"

DOCS = os.path.join(os.path.expanduser("~"), "Documents")
ROOT = os.path.join(DOCS, "TubeLoad")
APP_DIR = os.path.join(ROOT, "app")
OUT_DIRS = {"video": os.path.join(ROOT, "Video"), "audio": os.path.join(ROOT, "Music")}
CONFIG_FILE = os.path.join(APP_DIR, "config.json")
YTDLP_IOS = os.path.join(DOCS, "yt-dlp-ios.git")

# Same as yt-dlp-ios: web_safari (full formats, PO token from a-Shell's webview), then two
# clients that need no token. visionos needs no JS runtime either.
YOUTUBE_CLIENTS = ["web_safari", "web_embedded", "visionos"]

# ----------------------------------------------------------------------------------------
# Texts (same wording as the Android app)

STRINGS = {
    "en": {
        "banner": "TubeLoad for iPhone {v}",
        "ask_link": "Paste a video link and press Enter:",
        "from_clipboard": "Link from clipboard: {url}",
        "loading": "Loading video info…",
        "mode": "What do you want?  1 = Video   2 = Music",
        "quality": "Choose quality (number):",
        "best": "Best",
        "automatic": "Automatic",
        "low": "Low quality",
        "mp3_best": "Best quality",
        "mp3_good": "Good quality, smaller file",
        "mp3_small": "Smallest file",
        "m4a": "M4A · Original",
        "no_conversion": "No conversion",
        "downloading": "Downloading…",
        "saved": "Saved: {path}",
        "where": "Find it in Files → On My iPhone → a-Shell → TubeLoad → {folder}",
        "open": "Open it now (play it, or share/save to Files, a USB drive or iCloud)? [Y/n] ",
        "invalid": "Invalid choice, try again.",
        "no_link": "No link found.",
        "lang_set": "Language: English. For Georgian type: tubeload --lang ka",
        "yt_helper_missing": "Note: the YouTube helper is not installed — run the installer again for full YouTube quality.",
        "err_bot": "YouTube flagged the request as a bot. Try another network (Wi-Fi ↔ mobile data) or try again later.",
        "err_private": "This video is private.",
        "err_age": "This video is age-restricted and can't be downloaded without signing in.",
        "err_unavailable": "This video is unavailable.",
        "err_unsupported": "This link isn't supported.",
        "err_network": "Connection problem. Check your internet and try again.",
        "err_login": "{p} requires signing in for this post. Only public posts can be downloaded.",
        "err_region": "This post isn't available in your region.",
        "failed": "Download failed: {msg}",
    },
    "ka": {
        "banner": "TubeLoad iPhone-ისთვის {v}",
        "ask_link": "ჩასვი ვიდეოს ბმული და დააჭირე Enter:",
        "from_clipboard": "ბმული ბუფერიდან: {url}",
        "loading": "ვიდეოს ინფორმაცია იტვირთება…",
        "mode": "რა გინდა?  1 = ვიდეო   2 = მუსიკა",
        "quality": "აირჩიე ხარისხი (ნომერი):",
        "best": "საუკეთესო",
        "automatic": "ავტომატური შერჩევა",
        "low": "დაბალი ხარისხი",
        "mp3_best": "საუკეთესო ხარისხი",
        "mp3_good": "კარგი ხარისხი, პატარა ფაილი",
        "mp3_small": "ყველაზე პატარა ფაილი",
        "m4a": "M4A · ორიგინალი",
        "no_conversion": "კონვერტაციის გარეშე",
        "downloading": "მიმდინარეობს გადმოწერა…",
        "saved": "შენახულია: {path}",
        "where": "იპოვი: Files → On My iPhone → a-Shell → TubeLoad → {folder}",
        "open": "გავხსნა ახლა (მოსმენა/ყურება, ან გაზიარება/შენახვა Files-ში, USB ფლეშკაზე, iCloud-ში)? [Y/n] ",
        "invalid": "არასწორი არჩევანი, სცადე თავიდან.",
        "no_link": "ბმული ვერ ვიპოვე.",
        "lang_set": "ენა: ქართული. ინგლისურისთვის ჩაწერე: tubeload --lang en",
        "yt_helper_missing": "შენიშვნა: YouTube-ის დამხმარე არ არის დაყენებული — YouTube-ის სრული ხარისხისთვის ინსტალერი ხელახლა გაუშვი.",
        "err_bot": "YouTube-მა მოთხოვნა ბოტად ჩათვალა. სცადე სხვა ქსელით (Wi-Fi ↔ მობილური ინტერნეტი) ან ცოტა ხანში.",
        "err_private": "ეს ვიდეო პირადია.",
        "err_age": "ვიდეოს ასაკობრივი შეზღუდვა აქვს და ავტორიზაციის გარეშე არ იწერება.",
        "err_unavailable": "ვიდეო მიუწვდომელია.",
        "err_unsupported": "ეს ბმული არ არის მხარდაჭერილი.",
        "err_network": "ინტერნეტთან კავშირის პრობლემაა. შეამოწმე კავშირი და სცადე თავიდან.",
        "err_login": "{p} ამ პოსტისთვის ავტორიზაციას ითხოვს. გადმოიწერება მხოლოდ საჯარო პოსტები.",
        "err_region": "ეს პოსტი შენს რეგიონში მიუწვდომელია.",
        "failed": "გადმოწერა ვერ მოხერხდა: {msg}",
    },
}

PLATFORMS = [("youtube", "YouTube"), ("tiktok", "TikTok"), ("instagram", "Instagram"), ("facebook", "Facebook")]


def load_config():
    try:
        with open(CONFIG_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_config(cfg):
    os.makedirs(APP_DIR, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f)


class T:
    """Current language texts."""

    lang = "en"

    @classmethod
    def s(cls, key, **kw):
        return STRINGS[cls.lang][key].format(**kw)


# ----------------------------------------------------------------------------------------
# Helpers (same logic as the Android app)

URL_RE = re.compile(r"https?://\S+")


def extract_url(text):
    text = (text or "").strip()
    m = URL_RE.search(text)
    if m:
        return m.group(0).rstrip(".,)]\"'")
    if text and " " not in text and "." in text:
        return "https://" + text
    return None


def clipboard_text():
    for cmd in (["pbpaste"],):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            if out.returncode == 0 and out.stdout:
                return out.stdout
        except (OSError, subprocess.SubprocessError):
            pass
    return ""


def fmt_bytes(n):
    if not n or n <= 0:
        return ""
    if n >= 1 << 30:
        return "%.2f GB" % (n / 1073741824)
    if n >= 1 << 20:
        return "%.1f MB" % (n / 1048576)
    return "%d KB" % (n // 1024)


def fmt_duration(sec):
    sec = int(sec or 0)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return "%d:%02d:%02d" % (h, m, s) if h else "%d:%02d" % (m, s)


def platform_title(info):
    key = (info.get("extractor_key") or "").lower()
    for k, title in PLATFORMS:
        if key.startswith(k):
            return title
    return info.get("extractor_key") or "Web"


def quality_name(res):
    if res >= 4320:
        return "8K"
    if res >= 2160:
        return "4K Ultra HD"
    if res >= 1440:
        return "2K Quad HD"
    if res >= 1080:
        return "Full HD"
    if res >= 720:
        return "HD"
    if res >= 480:
        return "SD"
    return T.s("low")


def _size(f):
    return f.get("filesize") or f.get("filesize_approx") or 0


def _has_video(f):
    return f.get("vcodec") not in (None, "none")


def _has_audio(f):
    return f.get("acodec") not in (None, "none")


def _res(f):
    w, h = f.get("width") or 0, f.get("height") or 0
    return min(w, h) if (w and h) else max(w, h)


def video_options(info):
    """[(label, sublabel, height or None, size)] — highest first."""
    formats = info.get("formats") or []
    duration = info.get("duration") or 0
    audios = [f for f in formats if _has_audio(f) and not _has_video(f) and _size(f) > 0]
    m4a = [f for f in audios if f.get("ext") == "m4a" and 0 < (f.get("abr") or 0) <= 160]
    best_audio = max(m4a or audios, key=lambda f: f.get("abr") or 0, default=None)
    audio_size = _size(best_audio) if best_audio else 0

    by_res = {}
    for f in formats:
        if _has_video(f) and _res(f) >= 144:
            by_res.setdefault(_res(f), []).append(f)
    options = []
    for res in sorted(by_res, reverse=True):
        cands = by_res[res]
        max_fps = max(int(f.get("fps") or 0) for f in cands)
        chosen = sorted(
            cands,
            key=lambda f: (
                int(f.get("fps") or 0),
                _size(f) > 0,
                (f.get("vcodec") or "").startswith("avc"),
                f.get("tbr") or 0,
            ),
            reverse=True,
        )[0]
        size = _size(chosen) or (int((chosen.get("tbr") or 0) * 125 * duration))
        if size and not _has_audio(chosen):
            size += audio_size
        label = "%dp%s" % (res, max_fps if max_fps > 30 else "")
        options.append((label, quality_name(res), res, size))
    return options or [(T.s("best"), T.s("automatic"), None, 0)]


def audio_options(info):
    """[(label, sublabel, key, size)]"""
    duration = info.get("duration") or 0
    m4a = [f for f in (info.get("formats") or []) if _has_audio(f) and not _has_video(f) and f.get("ext") == "m4a"]
    m4a_best = max(m4a, key=lambda f: f.get("abr") or 0, default=None)

    def est(kbps):
        return int(duration * kbps * 1000 / 8) if duration else 0

    return [
        ("MP3 · 320 kbps", T.s("mp3_best"), "mp3-320", est(320)),
        ("MP3 · 192 kbps", T.s("mp3_good"), "mp3-192", est(192)),
        ("MP3 · 128 kbps", T.s("mp3_small"), "mp3-128", est(128)),
        (T.s("m4a"), T.s("no_conversion"), "m4a", _size(m4a_best) if m4a_best else 0),
    ]


def friendly_error(message):
    lines = [l.strip() for l in str(message).splitlines() if l.strip()]
    line = next((l for l in reversed(lines) if l.startswith("ERROR:")), lines[-1] if lines else "")
    low = line.lower()
    m = re.match(r"^ERROR:\s*\[(\w+)", line)
    platform = None
    if m:
        for k, title in PLATFORMS:
            if m.group(1).lower().startswith(k):
                platform = title
    if "confirm your age" in low or "age-restricted" in low or "age restricted" in low:
        return T.s("err_age")
    if "not a bot" in low:
        return T.s("err_bot")
    if "ip address is blocked" in low or "not available in your country" in low or ("geo" in low and "restrict" in low):
        return T.s("err_region")
    if "private video" in low or "you do not have permission" in low:
        return T.s("err_private")
    if any(w in low for w in ("login", "log in", "sign in", "cookies", "rate-limit", "rate limit")):
        return T.s("err_login", p=platform or "This site")
    if "unsupported url" in low:
        return T.s("err_unsupported")
    if any(w in str(message).lower() for w in ("unable to resolve", "getaddrinfo", "network is unreachable", "timed out")):
        return T.s("err_network")
    if "video unavailable" in low or "not available" in low:
        return T.s("err_unavailable")
    return line.replace("ERROR:", "").strip()[:300]


# ----------------------------------------------------------------------------------------
# yt-dlp

def load_youtube_helper():
    """Import yt-dlp-ios's solver modules (a-Shell only). Returns True when they are active."""
    if not os.path.isdir(YTDLP_IOS):
        return False
    sys.path.insert(0, YTDLP_IOS)
    try:
        import ashell_jsc  # noqa: F401 - registers a-Shell's jsc as yt-dlp's JS challenge solver
        import ashell_pot  # noqa: F401 - registers the BotGuard PO token provider
        return ashell_jsc.unavailable_reason() is None
    except Exception:
        return False


def base_options(ffmpeg=None, youtube_helper=False):
    opts = {
        "noplaylist": True,
        "playlist_items": "1",
        "remote_components": ["ejs:github"],
        "socket_timeout": 20,
        "retries": 10,
        "fragment_retries": 10,
        "http_chunk_size": 10485760,
        "no_warnings": True,
    }
    if youtube_helper:
        opts["extractor_args"] = {"youtube": {"player_client": YOUTUBE_CLIENTS}}
    elif shutil.which("node"):  # on a computer: use Node.js if there is one
        opts["js_runtimes"] = {"node": {}}
    if ffmpeg:
        opts["ffmpeg_location"] = ffmpeg
    return opts


def download(yt_dlp, url, choice, base, dry_run=False):
    """choice: ("video", height|None) or ("audio", key). Returns the saved file path."""
    kind, value = choice
    out_dir = OUT_DIRS[kind]
    os.makedirs(out_dir, exist_ok=True)
    opts = dict(base)
    opts["outtmpl"] = os.path.join(out_dir, "%(title).120B.%(ext)s")
    pps = [{"key": "FFmpegMetadata", "add_metadata": True}]
    if kind == "video":
        sort = ["res:%d" % value if value else "res", "fps", "vcodec:h264", "acodec:m4a"]
        opts.update({"format": "bv*+ba/b", "format_sort": sort, "merge_output_format": "mp4"})
        pps.insert(0, {"key": "FFmpegVideoRemuxer", "preferedformat": "mp4"})
    elif value == "m4a":
        opts["format"] = "ba[ext=m4a]/ba/b"
        pps.insert(0, {"key": "FFmpegExtractAudio", "preferredcodec": "m4a"})
    else:
        opts.update({"format": "ba/b", "writethumbnail": True})
        pps.insert(0, {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": value.split("-")[1]})
        pps.append({"key": "FFmpegThumbnailsConvertor", "format": "jpg", "when": "before_dl"})
        pps.append({"key": "EmbedThumbnail"})
    opts["postprocessors"] = pps
    if dry_run:
        opts["simulate"] = True
        opts["postprocessors"] = []
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=not dry_run)
        if dry_run:
            fmt = info.get("format_id") or "?"
            print("[dry-run] format %s  %s" % (fmt, info.get("resolution") or ""))
            return None
        files = [d.get("filepath") for d in (info.get("requested_downloads") or []) if d.get("filepath")]
        files = [p for p in files if os.path.exists(p)]
        return files[-1] if files else None


def ask(prompt, count):
    while True:
        answer = "".join(ch for ch in input(prompt + " ") if ch.isdigit())
        if answer and 1 <= int(answer) <= count:
            return int(answer)
        print(T.s("invalid"))


def main(argv=None):
    p = argparse.ArgumentParser(description="TubeLoad for iPhone (a-Shell)")
    p.add_argument("url", nargs="?")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--video", help="height (e.g. 1080) or best")
    g.add_argument("--audio", choices=["mp3-320", "mp3-192", "mp3-128", "m4a"])
    p.add_argument("--lang", choices=["en", "ka"])
    p.add_argument("--no-open", action="store_true", help="don't offer to open the file")
    p.add_argument("--dry-run", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--ffmpeg", help=argparse.SUPPRESS)
    p.add_argument("--version", action="version", version=VERSION)
    args = p.parse_args(argv)

    # ქართული ტექსტი ნებისმიერ ტერმინალში (a-Shell უკვე UTF-8-ია)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and (stream.encoding or "").lower() not in ("utf-8", "utf8"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    cfg = load_config()
    if args.lang:
        cfg["lang"] = args.lang
        save_config(cfg)
    T.lang = cfg.get("lang", "en")
    print(T.s("banner", v=VERSION))
    if args.lang:
        print(T.s("lang_set"))
        if not args.url:
            return 0

    try:
        import yt_dlp
    except ImportError:
        print("yt-dlp is not installed. Run the installer:  sh install.sh")
        return 1

    url = extract_url(args.url or "")
    if not url:
        url = extract_url(clipboard_text())
        if url:
            print(T.s("from_clipboard", url=url))
    if not url:
        url = extract_url(input(T.s("ask_link") + " "))
    if not url:
        print(T.s("no_link"))
        return 1

    helper = load_youtube_helper()
    is_youtube = "youtu" in url
    if is_youtube and not helper and os.path.isdir(DOCS) and sys.platform == "darwin":
        print(T.s("yt_helper_missing"))
    base = base_options(args.ffmpeg, youtube_helper=helper and is_youtube)

    choice = None
    if args.video:
        choice = ("video", None if args.video == "best" else int(args.video))
    elif args.audio:
        choice = ("audio", args.audio)

    try:
        if choice is None:
            print(T.s("loading"))
            with yt_dlp.YoutubeDL(dict(base, quiet=True)) as ydl:
                info = ydl.extract_info(url, download=False)
            print()
            print("  " + (info.get("title") or ""))
            meta = [platform_title(info), info.get("uploader"), fmt_duration(info.get("duration")) if info.get("duration") else None]
            print("  " + " · ".join(m for m in meta if m))
            print()
            mode = ask(T.s("mode"), 2)
            opts = video_options(info) if mode == 1 else audio_options(info)
            for i, (label, sub, _, size) in enumerate(opts, 1):
                print("  %d) %-16s %-28s %s" % (i, label, sub, ("~" + fmt_bytes(size)) if size else ""))
            n = ask(T.s("quality"), len(opts))
            choice = ("video" if mode == 1 else "audio", opts[n - 1][2])

        print(T.s("downloading"))
        started = time.time()
        path = download(yt_dlp, url, choice, base, dry_run=args.dry_run)
    except Exception as e:  # yt_dlp.utils.DownloadError and friends
        print(T.s("failed", msg=friendly_error(e)))
        return 1

    if args.dry_run:
        return 0
    if not path:
        print(T.s("failed", msg="?"))
        return 1
    print()
    print(T.s("saved", path=path))
    print(T.s("where", folder=os.path.basename(os.path.dirname(path))))
    print("(%ds)" % (time.time() - started))
    on_iphone = sys.platform in ("darwin", "ios") and os.path.isdir(DOCS)
    if on_iphone and not args.no_open:
        try:
            if input(T.s("open")).strip().lower() in ("", "y", "yes", "კი", "k"):
                # a-Shell: Quick Look — play it, or use Share → Save to Files (USB, iCloud…)
                subprocess.run(["view", path])
        except (EOFError, OSError):
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
