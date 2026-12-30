import gzip
import random
import time
import urllib.error
import urllib.request


UA = "pitogyrosint/0.1 (personal use)"

RETRY = {
    429,
    500,
    502,
    503,
    504,
}


class Bucket:
    def __init__(self, rate=0.9, cap=4.0):
        self.rate = rate
        self.cap = cap
        self.tok = cap
        self.last = time.monotonic()

    def take(self):
        while True:
            now = time.monotonic()
            self.tok = min(self.cap, self.tok + (now - self.last) * self.rate)
            self.last = now

            if self.tok >= 1:
                self.tok -= 1
                return

            time.sleep((1 - self.tok) / self.rate)


class Resp:
    def __init__(self, code, body, url):
        self.code = code
        self.body = body
        self.url = url

    def text(self):
        return self.body.decode("utf-8", "replace")

    @property
    def ok(self):
        return self.code < 400


class Client:
    def __init__(self, rate=0.9, cap=4.0, wait=20.0, tries=4, gap=(0.25, 0.95)):
        self.b = Bucket(rate, cap)
        self.wait = wait
        self.tries = tries
        self.gap = gap
        self.n = 0

    def one(self, url):
        h = {
            "User-Agent": UA,
            "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
            "Accept-Language": "el-GR,el;q=0.9,en;q=0.5",
            "Accept-Encoding": "gzip",
        }

        req = urllib.request.Request(url, headers=h)

        try:
            with urllib.request.urlopen(req, timeout=self.wait) as r:
                raw = r.read()

                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)

                return Resp(r.status, raw, url)

        except urllib.error.HTTPError as e:
            body = e.read() or b""

            if e.headers and e.headers.get("Content-Encoding") == "gzip":
                body = gzip.decompress(body)

            return Resp(e.code, body, url)

    def get(self, url):
        d = 1.0
        last = None

        for i in range(self.tries + 1):
            self.b.take()

            try:
                r = self.one(url)

            except (urllib.error.URLError, TimeoutError):
                if i == self.tries:
                    raise

                time.sleep(d + random.uniform(*self.gap))
                d = min(d * 2, 30)
                continue

            self.n += 1
            last = r

            if r.code not in RETRY:
                time.sleep(random.uniform(*self.gap))
                return r

            if r.code == 429:
                d = max(d, 15.0)

            time.sleep(d + random.uniform(*self.gap))
            d = min(d * 2, 30)

        return last
