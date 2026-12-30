import re
import unicodedata


DIGR = [
    ("th", "θ"),
    ("ch", "χ"),
    ("ps", "ψ"),
    ("ks", "ξ"),
    ("ou", "ου"),
    ("oy", "ου"),
    ("mp", "μπ"),
    ("nt", "ντ"),
    ("gk", "γκ"),
]

LAT = {
    "a": "α",
    "b": "β",
    "v": "β",
    "g": "γ",
    "d": "δ",
    "e": "ε",
    "z": "ζ",
    "h": "η",
    "i": "ι",
    "k": "κ",
    "l": "λ",
    "m": "μ",
    "n": "ν",
    "x": "ξ",
    "o": "ο",
    "p": "π",
    "r": "ρ",
    "s": "σ",
    "t": "τ",
    "u": "υ",
    "f": "φ",
    "c": "κ",
    "y": "υ",
    "w": "ω",
    "j": "ζ",
    "q": "κ",
}

VOW = str.maketrans({
    "η": "ι",
    "ω": "ο",
})

SEP = re.compile(r"[.\-_/'’]+")
SP = re.compile(r"\s+")
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
EN = re.compile(r"[a-z]")


def strip(s):
    out = ""
    for c in unicodedata.normalize("NFD", s):
        if not unicodedata.combining(c):
            out += c
    return out


def fold(s):
    t = strip(s).casefold()
    t = t.translate(VOW)
    t = t.replace("ς", "σ")
    t = SEP.sub(" ", t)
    return SP.sub(" ", t).strip()


def latin(s):
    t = fold(s)
    for a, b in DIGR:
        t = t.replace(a, b)

    out = ""
    for c in t:
        out += LAT.get(c, c)
    return out


def key(s):
    if EN.search(s) and not GR.search(s):
        return latin(s)
    return fold(s)


def hit(q, *vals):
    k = key(q)

    for v in vals:
        if v and k in fold(v):
            return True

    return False
