"""Fetcher for laws.gov.ag (robots: no Crawl-delay). Up to 5 requests in flight across threads; a 0.3 s gap
between request starts; back off on 429/5xx; callers stop after repeated 403/429/unreachable."""
import time, threading, urllib.request, urllib.parse, urllib.error
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
_SEM = threading.BoundedSemaphore(5)
_LOCK = threading.Lock()
_last = [0.0]
GAP = 0.3
_pause_until = [0.0]


def _gate():
    with _LOCK:
        now = time.time()
        d = max(_last[0] + GAP, _pause_until[0]) - now
        if d > 0:
            time.sleep(d)
        _last[0] = time.time()


def fetch(url, tries=4, timeout=180):
    backoff = 60
    for t in range(tries):
        with _SEM:
            _gate()
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return r.status, r.read(), dict(r.headers)
            except urllib.error.HTTPError as e:
                if e.code == 429 or e.code >= 500:
                    if t == tries - 1:
                        return e.code, b"", {}
                    with _LOCK:
                        _pause_until[0] = time.time() + backoff
                    backoff *= 2
                    continue
                return e.code, b"", {}
            except Exception:
                if t == tries - 1:
                    return -1, b"", {}
                with _LOCK:
                    _pause_until[0] = time.time() + 30
                continue
    return -1, b"", {}


def quote_url(u):
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(urllib.parse.unquote(p.path)), p.query, ""))
