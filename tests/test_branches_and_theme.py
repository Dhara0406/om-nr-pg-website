import json
import re
import subprocess

from conftest import ROOT, parse
from test_contrast import contrast

MEMNAGAR = "SUR NO. 3, Rabari Vas, Anand Park, 81, Memnagar, Ahmedabad, Gujarat 380052"
GHATLODIA = "A-3, Mehuni Society-3, Bhagyoday Society, nr. Shivnagar, Ghatlodiya, Ahmedabad, Gujarat 380061"
GHATLODIA_MAPS = "https://maps.app.goo.gl/NqCMUnSezLJajPvcA"
GHATLODIA_EMBED = ("https://maps.google.com/maps?q=OM+NR+Paying+guest,+Mehuni+Society-3,+Bhagyoday+Society,"
                   "+Ghatlodiya,+Ahmedabad+380061&output=embed")


def run_js(mode, script, scenario):
    out = subprocess.run(["node", str(ROOT / "tests" / "page_harness.js"), mode, str(ROOT / "js" / script),
                          json.dumps(scenario)], capture_output=True, text=True, timeout=20)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


# --- Two branches -------------------------------------------------------------

def test_title_and_hero_mention_both_branches(page):
    title = page.find_all("title")[0].text()
    h1 = page.find_all("h1")[0].text()
    for area in ["Memnagar", "Ghatlodia"]:
        assert area in title and area in h1


def test_both_branches_have_address_map_and_directions(page):
    loc = page.by_id("location")
    text = loc.text()
    assert MEMNAGAR in text and GHATLODIA in text
    assert loc.find_all("iframe", src=GHATLODIA_EMBED)
    assert loc.find_all("iframe", src="https://maps.google.com/maps?q=OM+NR+Paying+Guest+Memnagar+Ahmedabad&output=embed")
    assert loc.find_all("a", href=GHATLODIA_MAPS)


def test_location_tabs_are_accessible(page):
    tablist = page.find_all(role="tablist")
    assert tablist
    tabs = tablist[0].find_all("button", role="tab")
    assert [t.text() for t in tabs] == ["Memnagar", "Ghatlodia"]
    for t in tabs:
        panel = page.by_id(t.attrs["aria-controls"])
        assert panel is not None and panel.attrs.get("role") == "tabpanel"


def test_footer_lists_both_addresses(page):
    text = page.by_id("contact").text()
    assert MEMNAGAR in text and GHATLODIA in text


def test_clicking_ghatlodia_tab_shows_its_panel():
    r = run_js("tabs", "locations.js", {"click": 1})
    assert r["afterInit"] == {"memnagar": False, "ghatlodia": True}
    assert r["hidden"] == {"memnagar": True, "ghatlodia": False}
    assert r["selected"] == ["false", "true"]


def test_locations_script_included(page):
    s = page.find_all("script", src="js/locations.js")
    assert s and "defer" in s[0].attrs


# --- Dark / light mode -----------------------------------------------------------

def test_theme_toggle_button(page):
    btn = page.by_id("theme-toggle")
    assert btn is not None and btn.tag == "button" and btn.attrs.get("aria-label")


def test_theme_script_runs_in_head_without_defer():
    head = parse(ROOT / "index.html").find_all("head")[0]
    s = head.find_all("script", src="js/theme.js")
    assert s and "defer" not in s[0].attrs and "async" not in s[0].attrs


def test_theme_follows_device_setting_first():
    assert run_js("theme", "theme.js", {"stored": None, "prefersDark": True})["initial"] == "dark"
    assert run_js("theme", "theme.js", {"stored": None, "prefersDark": False})["initial"] == "light"


def test_saved_choice_wins_over_device_setting():
    assert run_js("theme", "theme.js", {"stored": "light", "prefersDark": True})["initial"] == "light"


def test_toggle_switches_and_remembers():
    r = run_js("theme", "theme.js", {"stored": None, "prefersDark": False, "clicks": 1})
    assert r["theme"] == "dark" and r["stored"] == "dark"
    assert r["label"] == "Switch to light mode" and r["pressed"] == "true"
    r = run_js("theme", "theme.js", {"stored": None, "prefersDark": False, "clicks": 2})
    assert r["theme"] == "light" and r["stored"] == "light" and r["label"] == "Switch to dark mode"


def test_toggle_works_when_storage_is_blocked():
    r = run_js("theme", "theme.js", {"stored": None, "prefersDark": False, "clicks": 1, "storageThrows": True})
    assert r["initial"] == "light" and r["theme"] == "dark"


def _dark_vars():
    css = (ROOT / "css" / "style.css").read_text(encoding="utf-8")
    block = re.search(r'\[data-theme="dark"\]\s*\{([^}]*)\}', css).group(1)
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))


def test_dark_mode_text_is_readable():
    v = _dark_vars()
    for bg in ["bg", "surface", "tint"]:
        for fg in ["ink", "muted", "amber-text", "link"]:
            assert contrast(v[fg], v[bg]) >= 4.5, (fg, bg)
