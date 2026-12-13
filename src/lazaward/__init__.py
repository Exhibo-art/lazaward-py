"""Colour palettes from historic sites and objects of the Middle East and North Africa."""
from __future__ import annotations

import csv
import json
from importlib import resources

__version__ = "0.1.0"
__all__ = ["palettes", "get", "info", "credits", "cmap", "register"]

palettes: dict = json.loads(
    resources.files(__package__).joinpath("palettes.json").read_text(encoding="utf-8")
)


def _palette(name: str) -> dict:
    try:
        return palettes[name]
    except KeyError:
        raise ValueError(f"Unknown palette '{name}'. See lazaward.palettes.keys().") from None


# sRGB <-> CIE Lab (D65), enough for smooth interpolation
def _to_lab(hex_: str):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    x = (0.4124 * lin[0] + 0.3576 * lin[1] + 0.1805 * lin[2]) / 0.95047
    y = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    z = (0.0193 * lin[0] + 0.1192 * lin[1] + 0.9505 * lin[2]) / 1.08883
    f = [t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116 for t in (x, y, z)]
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])


def _from_lab(lab) -> str:
    L, a, b = lab
    fy = (L + 16) / 116
    fx, fz = fy + a / 500, fy - b / 200
    inv = [t ** 3 if t ** 3 > 0.008856 else (t - 16 / 116) / 7.787 for t in (fx, fy, fz)]
    x, y, z = inv[0] * 0.95047, inv[1], inv[2] * 1.08883
    lin = (3.2406 * x - 1.5372 * y - 0.4986 * z,
           -0.9689 * x + 1.8758 * y + 0.0415 * z,
           0.0557 * x - 0.2040 * y + 1.0570 * z)
    rgb = [12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in lin]
    return "#" + "".join(f"{round(min(1, max(0, c)) * 255):02X}" for c in rgb)


def _ramp(stops: list[str], n: int) -> list[str]:
    labs = [_to_lab(s) for s in stops]
    if n == 1:
        return [stops[0]]
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(labs) - 1)
        j = min(int(t), len(labs) - 2)
        u = t - j
        out.append(_from_lab([a + (b - a) * u for a, b in zip(labs[j], labs[j + 1])]))
    return out


def get(name: str, n: int | None = None, kind: str = "discrete", reverse: bool = False) -> list[str]:
    """Return hex colours from a palette.

    kind="discrete" gives colours in contrast order (the first few are the most
    distinct). kind="continuous" interpolates a dark-to-light gradient in Lab space.
    """
    p = _palette(name)
    if kind == "discrete":
        cols = [p["colors"][i - 1] for i in p["order"]]
        n = len(cols) if n is None else n
        if not 1 <= n <= len(cols):
            raise ValueError(f"Palette '{name}' has {len(cols)} colours. Use kind='continuous' for more.")
        out = cols[:n]
    elif kind == "continuous":
        out = _ramp(p["gradient"] or p["colors"], 256 if n is None else n)
    else:
        raise ValueError("kind must be 'discrete' or 'continuous'.")
    return out[::-1] if reverse else out


def info(kind: str | None = None, cvd_safe: bool = False) -> list[dict]:
    """Palette metadata: type, colour count, CVD flag, place, source and Exhibo link."""
    rows = []
    for k, p in palettes.items():
        if kind and p["type"] not in (kind, "both"):
            continue
        if cvd_safe and p["cvd_safe"] is not True:
            continue
        rows.append({"name": k, "type": p["type"], "n_colors": len(p["colors"]),
                     "cvd_safe": bool(p["cvd_safe"]), "place": p["place"],
                     "source": p["source"], "url": p["url"]})
    return rows


def credits() -> list[dict]:
    """Source photographs with licence and author."""
    text = resources.files(__package__).joinpath("CREDITS.csv").read_text(encoding="utf-8")
    return list(csv.DictReader(text.splitlines()))


def cmap(name: str, kind: str = "continuous", reverse: bool = False):
    """Return a matplotlib colormap (needs matplotlib)."""
    from matplotlib.colors import LinearSegmentedColormap, ListedColormap
    cols = get(name, kind=kind, reverse=reverse)
    label = f"lz_{name}" + ("_r" if reverse else "")
    if kind == "discrete":
        return ListedColormap(cols, name=label)
    return LinearSegmentedColormap.from_list(label, cols)


def register() -> list[str]:
    """Register every palette with matplotlib as 'lz_<name>' (continuous) and 'lz_<name>_d' (discrete)."""
    import matplotlib
    names = []
    for k in palettes:
        for kind, suffix in (("continuous", ""), ("discrete", "_d")):
            cm = cmap(k, kind)
            label = f"lz_{k}{suffix}"
            if label not in matplotlib.colormaps:
                matplotlib.colormaps.register(cm, name=label)
            names.append(label)
    return names
