"""WCAG contrast checks for text colours used on light backgrounds."""
import re

from conftest import ROOT

CSS = (ROOT / "css" / "style.css").read_text(encoding="utf-8")


def var(name):
    return re.search(rf"--{name}:\s*(#[0-9a-fA-F]{{6}})", CSS).group(1)


def rule(selector):
    return re.search(re.escape(selector) + r"\s*\{([^}]*)\}", CSS).group(1)


def resolve(value):
    value = value.strip()
    m = re.fullmatch(r"var\(--([\w-]+)\)", value)
    return var(m.group(1)) if m else value


def prop(selector, name):
    return resolve(re.search(rf"(?:^|;|\s){name}:\s*([^;]+)", rule(selector)).group(1))


def luminance(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = sorted([luminance(a), luminance(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


WHITE, TINT = "#ffffff", var("tint")


def test_section_labels_readable():
    color = prop(".eyebrow", "color")
    assert contrast(color, WHITE) >= 4.5 and contrast(color, TINT) >= 4.5


def test_mobile_bar_labels_readable():
    for sel in [".mobile-bar a", ".mobile-bar a:nth-child(2)", ".mobile-bar a:nth-child(3)"]:
        assert contrast(prop(sel, "color"), WHITE) >= 4.5, sel


def test_focus_ring_visible():
    outline = rule(":focus-visible")
    color = resolve(re.search(r"outline:\s*\S+\s+\S+\s+([^;]+)", outline).group(1))
    assert contrast(color, WHITE) >= 3
