# downloader.py
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import re

TIMEOUT = 15
MAX_WORKERS = 12
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


def extract_image_urls(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = set()
    attrs = ("src", "data-src", "data-original", "data-lazy-src", "data-actualsrc", "data-srcs")
    for img in soup.find_all("img"):
        for attr in attrs:
            v = img.get(attr)
            if v:
                if v.strip().startswith("[") and "http" in v:
                    m = re.search(r"https?://[^'\"\]]+", v)
                    if m:
                        v = m.group(0)
                urls.add(urljoin(base_url, v))
    return [u for u in urls if not u.lower().startswith("data:")]


def download_single_image(idx, img_url, folder, ts, referer):
    try:
        headers = HEADERS.copy()
        headers["Referer"] = referer
        resp = requests.get(img_url, headers=headers, timeout=TIMEOUT)
        resp.raise_for_status()
        filename = f"Weixin Image_{ts}_{idx:03d}.jpg"
        path = Path(folder) / filename
        with open(path, "wb") as f:
            f.write(resp.content)
        return True, str(path.name)
    except Exception:
        return False, img_url


def download_wechat_images(url, save_folder="downloads", max_workers=MAX_WORKERS):
    Path(save_folder).mkdir(parents=True, exist_ok=True)
    resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()
    html = resp.text
    img_urls = extract_image_urls(html, url)
    ts = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futures = [ex.submit(download_single_image, i, u, save_folder, ts, url)
                   for i, u in enumerate(img_urls, 1)]
        for f in as_completed(futures):
            ok, name = f.result()
            if ok:
                results.append(name)
    return results
