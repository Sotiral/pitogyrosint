from pitogyrosint import fold


def test_tonos():
    assert fold.fold("ΠΑΠΑΔΌΠΟΥΛΟΣ") == fold.fold("παπαδοπουλος")


def test_sigma():
    assert fold.fold("Νίκος") == fold.fold("ΝΙΚΟΣ")

def test_omega():
    assert fold.fold("Σωτήρης") == fold.fold("Σοτηρης")


def test_same_sound():
    assert fold.key("thanasis") == fold.fold("θανασης")
    assert fold.key("nikos") == fold.fold("ΝΙΚΟΣ")


def test_dialytika():
    assert fold.fold("πρωΐ") == fold.fold("πρωι")


def test_digr():
    assert fold.key("thanasis") == fold.fold("θανασης")


def test_plain():
    assert fold.key("papadopoulos") == fold.fold("παπαδοπουλος")


def test_seps():
    assert fold.fold("Α. Παπαδόπουλος") == "α παπαδοπουλοσ"


def test_hit():
    assert fold.hit("παπαδ", "ΑΘΑΝΑΣΙΟΣ ΠΑΠΑΔΟΠΟΥΛΟΣ")
    assert not fold.hit("παπαδ", "ΝΙΚΟΣ")
