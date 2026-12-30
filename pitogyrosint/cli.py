import argparse
import sys

from . import fold


def cmd_fold(a):
    print(fold.key(a.text))

    for t in a.rest:
        print(fold.fold(t))


def cmd_find(a):
    print("not wired yet")
    print(a.query, a.area, a.limit)


def main(argv=None):
    p = argparse.ArgumentParser(prog="pito")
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

    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
