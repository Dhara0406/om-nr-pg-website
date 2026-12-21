# OM NR PG Website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A one-page, mobile-first static website for OM NR PG with rooms, gallery, enquiry, map, and a Google review feature. No database.

**Architecture:** Plain `index.html`, one stylesheet, and one small script (`js/review.js`) for the copy-then-open-Google review box. The reviews display is a free third-party widget pasted into a marked placeholder, with a link fallback. Tests are Python (pytest) checks that parse the HTML and JS for the required content and links.

**Tech Stack:** HTML5, CSS (no framework), vanilla JavaScript, Python 3.13 + pytest for tests.

**Spec:** `docs/superpowers/specs/2026-12-21-om-nr-pg-website-design.md`

## Global Constraints

- Project root: `C:\Users\DharaTukadiy\Desktop\AI model\om-nr-pg-website\` (its own git repo, `git init` in Task 1).
- No backend, no database, no build step, no framework.
- Review URL, verbatim: `https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk`
- Enquiry form URL, verbatim: `https://docs.google.com/forms/d/e/1FAIpQLScjkauldhIQgVQHqgJTam0LJenxhS9qfBEErUQcdNmceJRFxQ/viewform`
- Phone: `+91 87581 62210`. Links: `tel:+918758162210` and `https://wa.me/918758162210`.
- Address, verbatim: `SUR NO. 3, Rabari Vas, Anand Park, 81, Memnagar, Ahmedabad, Gujarat 380052`
- Contact name: `Suresh Labana`. Business name: `OM NR PG`.
- Map: keyless embed `https://maps.google.com/maps?q=OM+NR+Paying+Guest+Memnagar+Ahmedabad&output=embed`.
- The review prompt is the same for every visitor. No rating-based branching (no review gating).
- Nothing is ever submitted to Google by the site. The guest posts the review themselves.
- External links that leave the site open in a new tab with `rel="noopener"`.

## Review Focus

- Clipboard API missing or denied (HTTP, older phone browsers): Google review page must still open.
- Empty review box: clicking the button still opens Google (no error, no blocking).
- Popup blockers: `window.open` must run synchronously inside the click handler, not after an awaited promise.
- Widget script fails to load or is not yet set up: the "See our reviews on Google" fallback link stays visible.
- Small phones (360px wide): no horizontal scroll; Call/WhatsApp buttons stay reachable in the sticky header.

---

### Task 1: Page structure and content

**Files:**
- Create: `index.html`, `css/style.css`, `images/.gitkeep`, `tests/test_site.py`, `.gitignore`

**Interfaces:**
- Produces: section ids `#rooms`, `#gallery`, `#reviews`, `#enquiry`, `#location`, `#contact`; `<section id="reviews">` left with a heading only (filled in Task 2); `<script src="js/review.js" defer>` tag before `</body>`.

- [ ] **Step 1: `git init` and write failing tests** in `tests/test_site.py`, using `html.parser` (stdlib) to load `index.html`:
  - `test_sections_exist`: all six ids above are present.
  - `test_rooms_listed`: page text contains `2 Sharing`, `3 Sharing`, `4 Sharing`, `5 Sharing`, `Full Safe Room`, `Outdoor View`.
  - `test_contact_details`: contains the address and contact name verbatim; has an `a[href="tel:+918758162210"]` and an `a[href="https://wa.me/918758162210"]`.
  - `test_enquiry_form_link`: an `<a>` with the enquiry form URL verbatim.
  - `test_map_embed`: an `<iframe>` whose `src` is the map URL verbatim.
  - `test_external_links_safe`: every `<a target="_blank">` has `noopener` in `rel`.
  - `test_mobile_viewport`: `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- [ ] **Step 2: Run** `python -m pytest tests -v`. Expected: FAIL (index.html missing).
- [ ] **Step 3: Build `index.html` and `css/style.css`**: sticky header (name, Call, WhatsApp), hero ("Safe, comfortable PG in Memnagar, Ahmedabad"), room cards, gallery grid of 6 placeholder images (`images/placeholder-1.svg`…, simple SVGs), enquiry (Google Form button and WhatsApp), location (map iframe and address), footer (name, phone). Mobile-first CSS, no horizontal scroll at 360px.
- [ ] **Step 4: Run** `python -m pytest tests -v`. Expected: PASS.
- [ ] **Step 5: Commit** "Add page structure and content".

### Task 2: Reviews section

**Files:**
- Modify: `index.html` (`#reviews`), `css/style.css`
- Create: `js/review.js`, `images/review-qr.png` (copy from `C:\Users\DharaTukadiy\Desktop\AI model\OM NR PG review QR\review-qr.png`), `tests/test_reviews.py`

**Interfaces:**
- Consumes: `#reviews` section and the script tag from Task 1.
- Produces: in `js/review.js`, `const REVIEW_URL` (the review URL) and `function openGoogleReview(event)`, bound to `#review-btn` clicks. DOM ids: `#review-text` (textarea), `#review-btn` (button), `#review-status` (aria-live message), `#reviews-widget` (placeholder div), `#reviews-fallback` (link).

- [ ] **Step 1: Write failing tests** in `tests/test_reviews.py`:
  - `test_review_link_and_qr`: `#reviews` has an `<a>` to the review URL verbatim and an `<img src="images/review-qr.png">` with non-empty `alt`; the file exists.
  - `test_review_box`: `#review-text`, `#review-btn`, `#review-status[aria-live]` exist.
  - `test_widget_placeholder_and_fallback`: `#reviews-widget` exists and has the HTML comment `WIDGET EMBED CODE GOES HERE`; `#reviews-fallback` links to `https://www.google.com/maps/search/?api=1&query=OM+NR+Paying+Guest+Memnagar+Ahmedabad`.
  - `test_review_js`: `js/review.js` contains the review URL verbatim; `window.open(` appears before any `await` in `openGoogleReview` (popup-blocker rule); it guards `navigator.clipboard` existence.
  - `test_no_gating`: no element in `#reviews` carries a star-rating input (`input[type=radio]` or `[data-rating]`).
- [ ] **Step 2: Run** `python -m pytest tests -v`. Expected: FAIL.
- [ ] **Step 3: Implement.** `openGoogleReview`: open `REVIEW_URL` in a new tab first. Then, if the text is non-empty and `navigator.clipboard?.writeText` exists, copy it and set the status to "Your review is copied. Paste it in Google and tap Post." Otherwise (or on failure) set the status to "Please write your review in the Google window." Markup: heading, widget placeholder and fallback link, textarea, button "Post my review on Google", direct link "Review us on Google", QR image with caption "Scan to review us on Google".
- [ ] **Step 4: Run** `python -m pytest tests -v`. Expected: PASS. Also open `index.html` in a browser, click the button with and without text, and confirm Google's review page opens and the status shows.
- [ ] **Step 5: Commit** "Add Google review section".

### Task 3: Handover README

**Files:**
- Create: `README.md`, `tests/test_readme.py`

- [ ] **Step 1: Failing test** `test_readme_sections`: `README.md` has the headings `## Edit content`, `## Add photos`, `## Set up the reviews widget`, `## Deploy`.
- [ ] **Step 2: Run** tests. Expected: FAIL.
- [ ] **Step 3: Write README**: how to change text and photos; Trustindex free Google Reviews widget sign-up (search "OM NR Paying Guest") and where to paste the embed code (the `WIDGET EMBED CODE GOES HERE` comment); free deploy on Netlify (drag-and-drop the folder) or GitHub Pages; pointing omnrpg.com at it if owned; the review link and QR file.
- [ ] **Step 4: Run** `python -m pytest tests -v`. Expected: all PASS.
- [ ] **Step 5: Commit** "Add handover README".
