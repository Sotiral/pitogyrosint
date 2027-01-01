import argparse
import sys
from pathlib import Path

from . import fold
from .cache import Cache


def cmd_fold(a):
    print(fold.key(a.text))

    for t in a.rest:
        print(fold.fold(t))


def cmd_find(a):
    print("not wired yet")
    print(a.query, a.area, a.limit, a.fresh)


def cmd_drop(a):
    Cache(a.cache).drop()
    print("cache dropped")


def main(argv=None):
    p = argparse.ArgumentParser(prog="pito")
    p.add_argument("--cache", default="~/.cache/pitogyrosint.db")
    p.add_argument("--ttl", type=int, default=604800)
    p.add_argument("--fresh", action="store_true")
    s = p.add_subparsers(dest="cmd", required=True)

    f = s.add_parser("fold")
    f.add_argument("text")
    f.add_argument("rest", nargs="*")
    f.set_defaults(fn=cmd_fold)

    d = s.add_parser("find")
    d.add_argument("query")
    d.add_argument("--area")
    d.add_argument("--limit", type=int, default=20)
    d.set_defaults(fn=cmd_find)

    x = s.add_parser("drop")
    x.set_defaults(fn=cmd_drop)

    a = p.parse_args(argv)
    a.cache = str(Path(a.cache).expanduser())
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
