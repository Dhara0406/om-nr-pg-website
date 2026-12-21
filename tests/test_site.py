from conftest import ROOT

ADDRESS = "SUR NO. 3, Rabari Vas, Anand Park, 81, Memnagar, Ahmedabad, Gujarat 380052"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScjkauldhIQgVQHqgJTam0LJenxhS9qfBEErUQcdNmceJRFxQ/viewform"
MAP_URL = "https://maps.google.com/maps?q=OM+NR+Paying+Guest+Memnagar+Ahmedabad&output=embed"


def test_sections_exist(page):
    for id_ in ["rooms", "gallery", "reviews", "enquiry", "location", "contact"]:
        assert page.by_id(id_) is not None, f"#{id_} missing"


def test_rooms_listed(page):
    text = page.by_id("rooms").text()
    for room in ["2 Sharing", "3 Sharing", "4 Sharing", "5 Sharing", "Full Safe Room", "Outdoor View"]:
        assert room in text, room


def test_contact_details(page):
    text = page.text()
    assert ADDRESS in text
    assert "Suresh Labana" in text
    assert page.find_all("a", href="tel:+918758162210")
    assert page.find_all("a", href="https://wa.me/918758162210")


def test_enquiry_form_link(page):
    assert page.find_all("a", href=FORM_URL)


def test_map_embed(page):
    assert page.find_all("iframe", src=MAP_URL)


def test_external_links_safe(page):
    for a in page.find_all("a", target="_blank"):
        assert "noopener" in a.attrs.get("rel", ""), a.attrs


def test_mobile_viewport(page):
    assert page.find_all("meta", name="viewport", content="width=device-width, initial-scale=1")


def test_review_script_included(page):
    scripts = page.find_all("script", src="js/review.js")
    assert scripts and "defer" in scripts[0].attrs


def test_gallery_uses_real_photos(page):
    imgs = page.by_id("gallery").find_all("img")
    assert len(imgs) == 3
    for img in imgs:
        src = img.attrs["src"]
        assert "placeholder" not in src and (ROOT / src).is_file(), src
        assert img.attrs.get("alt", "").strip()


def test_hero_uses_building_photo():
    css = (ROOT / "css" / "style.css").read_text(encoding="utf-8")
    assert "../images/building.jpg" in css
    assert (ROOT / "images" / "building.jpg").is_file()
