# OM NR PG website: design (short)

Date: 2026-12-21. Status: approved by user in conversation.

## Intent
Replace the Google Sites page (https://sites.google.com/view/httpsomnrpg-com) for OM NR PG, a paying-guest
accommodation in Memnagar, Ahmedabad, with a proper static website. Goal: win more guests and more Google
reviews, with nothing the client has to maintain.

## Goals
- Same content as the current site: room types (2/3/4/5 sharing, full safe room, outdoor view), address,
  phone, contact name (Suresh Labana), Google Map link, enquiry Google Form.
- Google review feature: "Review us on Google" button, the QR code, and an optional "type your review here"
  box that copies the text and opens Google's review page.
- Show existing Google reviews with a free third-party widget.
- Mobile-first: most visitors arrive from WhatsApp or Google on a phone.

## Non-goals / anti-goals
- No database and no backend. Nothing is stored by the site.
- Never post reviews to Google for anyone. Reviews are always written by the guest in their own Google account.
- No review gating: every visitor gets the same review prompt, whatever rating they would give.

## Constraints
- Static files only (HTML, CSS, a little JavaScript). No framework, no build step.
- Free hosting (GitHub Pages or Netlify). Custom domain omnrpg.com only if the client owns it.

## Approaches considered
1. **Plain static HTML/CSS/JS, one page (chosen).** Fast, free to host, and easy for anyone to edit.
2. Static site generator or framework (Next.js, Astro). More tooling than one page needs.
3. Keep Google Sites and add a button. Cheapest, but limited layout and no review text box.

Reviews display: free widget (chosen by user) rather than a Google Places API key with billing.

## Design
One page, sections in order:
1. Sticky header: name, Call and WhatsApp buttons.
2. Hero: photo and the line "Safe, comfortable PG in Memnagar, Ahmedabad".
3. Rooms: cards for 2/3/4/5 sharing, full safe room, outdoor view.
4. Gallery: the client's photos.
5. Reviews: free widget embed, a "Review us on Google" button, the QR code, and the optional text box
   (copies text to the clipboard, then opens
   https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk).
6. Enquiry: a button to the existing Google Form, plus WhatsApp.
7. Location: embedded Google Map (keyless embed) and the address.
8. Footer: contact name and phone.

## Left to the builder / open items
- Widget: Trustindex free Google Reviews widget (Elfsight as fallback). The client signs up and pastes the
  embed code into a marked placeholder. Until then, the section shows a "See our reviews on Google" link.
- Photos: placeholders until the client sends real ones.
- WhatsApp number: assumed to be the listed phone (+91 87581 62210). Client to confirm.
- Visual style: simple and clean, built by the builder.
