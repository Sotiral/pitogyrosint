from pitogyrosint.cache import Cache


def test_round(tmp_path):
    c = Cache(tmp_path / "x.db")
    c.put("u", 200, b"hi")
    assert c.page("u") == (200, b"hi")


def test_ttl(tmp_path):
    c = Cache(tmp_path / "x.db", ttl=0)
    c.put("u", 200, b"hi")
    assert c.page("u") is None


def test_area(tmp_path):
    c = Cache(tmp_path / "x.db")
    c.put_area("q", "1")
    assert c.area("q") == "1"


def test_drop(tmp_path):
    c = Cache(tmp_path / "x.db")
    c.put("u", 200, b"hi")
    c.drop()
    assert c.page("u") is None
