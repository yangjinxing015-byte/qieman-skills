"""File, URL and HTTP helpers. No project secrets in exported data."""
from __future__ import annotations
import hashlib
import json
import os
import re
import time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def fingerprint(s):
    return hashlib.sha256(str(s).encode("utf-8")).hexdigest()[:16]


def filename(s):
    return re.sub(r'[^a-zA-Z0-9_-]+', '_', s).strip('_')[:90] or 'untitled'


def http_get(url, token=None, binary=False, retries=3):
    headers = {"User-Agent": "qieman-figma-frontend-mapper/1.0"}
    if token:
        headers['X-Figma-Token'] = token
    req = Request(url, headers=headers)
    last = None
    for attempt in range(retries + 1):
        try:
            with urlopen(req, timeout=45) as r:
                body = r.read()
                return body if binary else json.loads(body.decode('utf-8'))
        except HTTPError as e:
            last = e
            if e.code not in (429, 500, 502, 503, 504) or attempt >= retries:
                raise RuntimeError(f'HTTP {e.code} ({urlsplit(url).netloc + urlsplit(url).path})') from e
            wait = min(10, int(e.headers.get('Retry-After', '0')) or 2 ** (attempt + 1))
        except (URLError, TimeoutError) as e:
            last = e
            if attempt >= retries:
                raise RuntimeError(f'Network error reaching {urlsplit(url).netloc}: {e}') from e
            wait = 2 ** (attempt + 1)
        time.sleep(wait)
    raise RuntimeError(str(last))


def load_env(path):
    if not Path(path).exists():
        return
    for raw in Path(path).read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if line and not line.startswith('#') and '=' in line:
            k, v = line.split('=', 1)
            if k not in os.environ:
                os.environ[k.strip()] = v.strip().strip('"').strip("'")


def safe_url(url):
    parsed = urlsplit(url)
    return parsed.scheme in ('http', 'https') and bool(parsed.netloc) and not parsed.username and not parsed.password
