import lazaward as lz

def test_palettes():
    assert len(lz.palettes) == 36
    for k, p in lz.palettes.items():
        assert len(p["colors"]) >= 8
        assert sorted(p["order"]) == list(range(1, len(p["colors"]) + 1))
        assert p["url"].startswith("https://exhibo.art/")

def test_get():
    assert len(lz.get("nubian", 4)) == 4
    assert len(lz.get("malwiya", 50, kind="continuous")) == 50
    assert lz.get("nubian", reverse=True) == lz.get("nubian")[::-1]
    g = lz.get("malwiya", 2, kind="continuous")
    assert g[0] == lz.palettes["malwiya"]["gradient"][0]

def test_errors():
    import pytest
    with pytest.raises(ValueError):
        lz.get("nope")
    with pytest.raises(ValueError):
        lz.get("nubian", 99)

def test_meta():
    assert len(lz.info()) == 36
    assert {r["palette"] for r in lz.credits()} == set(lz.palettes)

def test_matplotlib():
    import pytest
    pytest.importorskip("matplotlib")
    names = lz.register()
    import matplotlib
    assert "lz_aqsunqur" in matplotlib.colormaps and len(names) == 72
