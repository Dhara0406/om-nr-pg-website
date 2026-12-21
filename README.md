# OM NR PG website

A one-page website for OM NR PG, a paying guest accommodation in Memnagar, Ahmedabad.
It is plain HTML, CSS and a little JavaScript. There is no database and nothing to install:
open `index.html` in a browser to see it.

```
index.html          the whole page
css/style.css       colours, fonts and layout
js/review.js        the "Post my review on Google" button
images/             photos, placeholders and the review QR code
tests/              automated checks (optional, for developers)
```

## Edit content

Open `index.html` in any text editor (Notepad, VS Code) and change the text between the tags.
Each part of the page is marked with a comment, such as `<!-- Rooms -->` or `<!-- Location -->`.

Things you might change:
- **Phone / WhatsApp number:** search for `918758162210` and replace every occurrence.
  Phone links look like `tel:+918758162210`; WhatsApp links look like `https://wa.me/918758162210`
  (country code first, no `+`, no spaces).
- **Room descriptions:** in the `<!-- Rooms -->` section.
- **Enquiry form:** the link on the "Fill enquiry form" button.

- **Branches:** the `<!-- Location -->` section has one tab and panel per branch (Memnagar, Ghatlodia),
  each with its address, map and "Get directions" link. The footer repeats both addresses.

Colours are at the top of `css/style.css` (`--teal` and `--saffron`). Dark mode colours are in the
`[data-theme="dark"]` block just below. Visitors switch with the sun/moon button in the header;
the site starts in their device's mode and remembers their choice in their own browser.

## Add photos

The gallery shows three photos taken from the client's old Google Site:
`images/room-sharing.jpg`, `images/room-wardrobe.jpg` and `images/building.jpg`.
The building photo is also the background of the top banner (set in `css/style.css`, `.hero`).

To add or change a photo:
1. Put the photo in the `images/` folder, for example `room-2.jpg`.
   Resize it to about 1000–1200px wide first so the page stays fast.
2. In `index.html`, find the `<!-- Gallery -->` section and copy one `<figure>…</figure>` block.
3. Change `src="images/..."`, the `alt="..."` description and the caption.

## Set up the reviews widget

The "What our guests say" section can show your Google reviews using a free widget.
Until it is set up, visitors see a "See all our reviews on Google" link instead.

1. Go to **trustindex.io** and create a free account.
2. Choose **Google** as the review source and search for **OM NR Paying Guest, Memnagar**.
3. Pick a free widget layout (a slider or grid works well) and click to get the code.
4. Copy the embed code (a short `<script>` or `<div>` snippet).
5. In `index.html`, find the line `WIDGET EMBED CODE GOES HERE` inside `<div id="reviews-widget">`,
   and paste the code inside that `<div>`.
6. Save and refresh the page. Your reviews should appear above the Google link.

Elfsight (elfsight.com) has a similar free Google Reviews widget if you prefer it.
Free plans show the widget provider's small logo.

**Writing reviews.** The "Post my review on Google" button opens Google's review page for OM NR PG
and copies the guest's text so they can paste it. Guests always post from their own Google account;
this site never posts or stores reviews. Ask every guest for a review, not only happy ones:
Google's rules do not allow asking only satisfied customers.

- Review link: https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk
- QR code: `images/review-qr.png` (print it for reception or room doors)

## Deploy

The site is static, so it can be hosted for free.

**Netlify (easiest)**
1. Go to **app.netlify.com/drop**.
2. Drag the whole `om-nr-pg-website` folder onto the page.
3. Netlify gives you a link such as `https://something.netlify.app`. Rename it in Site settings.
4. To update the site later, drag the folder again on the site's **Deploys** page.

**GitHub Pages**
1. Create a GitHub repository and upload these files.
2. In the repository, go to **Settings → Pages**, choose the `main` branch and the root folder, and save.
3. The site appears at `https://<username>.github.io/<repository>/`.

**Your own domain (omnrpg.com)**
If the client owns omnrpg.com, add it under Netlify's **Domain management**
(or GitHub Pages' **Custom domain**) and follow the DNS steps shown there.
Both give free HTTPS.

## Run the checks (developers)

Requires Python 3 with pytest, and Node.js.

```
python -m pytest tests -q
```
