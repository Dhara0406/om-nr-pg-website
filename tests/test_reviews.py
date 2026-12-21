import json
import subprocess

from conftest import ROOT

REVIEW_URL = "https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk"
FALLBACK_URL = "https://www.google.com/maps/search/?api=1&query=OM+NR+Paying+Guest+Memnagar+Ahmedabad"


def run_review_js(text, clipboard):
    return run_review_js_with(text, clipboard)


def run_review_js_with(text, clipboard, exec_command=False):
    out = subprocess.run(
        ["node", str(ROOT / "tests" / "review_harness.js"), str(ROOT / "js" / "review.js"),
         json.dumps({"text": text, "clipboard": clipboard, "execCommand": exec_command})],
        capture_output=True, text=True, timeout=20,
    )
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


def test_review_link_and_qr(page):
    reviews = page.by_id("reviews")
    assert reviews.find_all("a", href=REVIEW_URL)
    qr = reviews.find_all("img", src="images/review-qr.png")
    assert qr and qr[0].attrs.get("alt", "").strip()
    assert (ROOT / "images" / "review-qr.png").is_file()


def test_review_box(page):
    assert page.by_id("review-text") is not None
    assert page.by_id("review-btn") is not None
    status = page.by_id("review-status")
    assert status is not None and "aria-live" in status.attrs


def test_widget_placeholder_and_fallback(page):
    widget = page.by_id("reviews-widget")
    assert widget is not None
    assert any("WIDGET EMBED CODE GOES HERE" in c for c in widget.all_comments())
    fallback = page.by_id("reviews-fallback")
    assert fallback is not None and fallback.attrs.get("href") == FALLBACK_URL
    assert widget not in list(fallback.iter())  # fallback stays visible outside the widget


def test_no_gating(page):
    reviews = page.by_id("reviews")
    assert not reviews.find_all("input", type="radio")
    assert not [n for n in reviews.iter() if "data-rating" in n.attrs]


def test_js_review_url():
    result = run_review_js("", "ok")
    assert result.get("reviewUrl") == REVIEW_URL


def test_opens_google_before_anything_async():
    # Popup blockers: window.open must run synchronously in the click handler.
    events = run_review_js("Great PG", "ok")["events"]
    names = [e[0] for e in events]
    assert names.index("open") < names.index("handler-returned")
    opened = events[names.index("open")]
    assert opened[1] == REVIEW_URL and opened[2] == "_blank" and "noopener" in opened[3]


def test_copies_text_and_tells_guest():
    result = run_review_js("  Great PG, clean rooms  ", "ok")
    assert ["clipboard", "Great PG, clean rooms"] in result["events"]
    assert "copied" in result["status"].lower()


def test_empty_text_still_opens_google():
    result = run_review_js("   ", "ok")
    names = [e[0] for e in result["events"]]
    assert "open" in names and "clipboard" not in names
    assert result["status"]


def test_no_clipboard_api_still_opens_google():
    result = run_review_js("Nice stay", "missing")
    assert "open" in [e[0] for e in result["events"]]
    assert "google" in result["status"].lower()


def test_clipboard_denied_still_opens_google():
    result = run_review_js("Nice stay", "reject")
    assert "open" in [e[0] for e in result["events"]]
    assert "copied" not in result["status"].lower()


def test_copy_happens_before_google_takes_focus():
    # On phones the new tab takes focus at once; copying afterwards fails.
    result = run_review_js("Great PG", "needs-focus")
    names = [e[0] for e in result["events"]]
    assert ["clipboard", "Great PG"] in result["events"]
    assert names.index("clipboard") < names.index("open")
    assert "copied" in result["status"].lower()


def test_no_clipboard_api_falls_back_to_execcommand():
    full = run_review_js_with("Nice stay", "missing", exec_command=True)
    names = [e[0] for e in full["events"]]
    assert "execCommand" in names and names.index("execCommand") < names.index("open")
    assert "copied" in full["status"].lower()


def test_copy_failure_tells_guest_to_copy_by_hand():
    result = run_review_js("Nice stay", "reject")
    assert "couldn't copy" in result["status"].lower()
