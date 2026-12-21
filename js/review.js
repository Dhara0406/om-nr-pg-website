// Google review helper. Nothing is stored or sent by this site:
// the guest writes and posts the review in their own Google account.
const REVIEW_URL = "https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk";

const MSG_COPIED = "Your review is copied. Paste it in the Google window and tap Post. Thank you!";
const MSG_WRITE = "Google is open in a new tab. Please write your review there and tap Post.";
const MSG_NOT_COPIED = "Google is open in a new tab, but we couldn't copy your text. Come back to this tab, copy your review, and paste it into Google.";

function setReviewStatus(message) {
  const status = document.getElementById("review-status");
  if (status) status.textContent = message;
}

// Older browsers without the Clipboard API: copy the textarea's selection synchronously.
function copyWithSelection(box) {
  try {
    box.select();
    return Boolean(document.execCommand("copy"));
  } catch (err) {
    return false;
  }
}

function openGoogleReview(event) {
  if (event) event.preventDefault();
  const box = document.getElementById("review-text");
  const text = box ? box.value.trim() : "";

  // 1. Start copying while this tab still has focus (phones move focus to the new tab).
  let copying = null;
  let copiedNow = false;
  if (text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      copying = navigator.clipboard.writeText(text);
    } else {
      copiedNow = copyWithSelection(box);
    }
  }

  // 2. Open Google synchronously in the click handler, so popup blockers allow it.
  window.open(REVIEW_URL, "_blank", "noopener");

  // 3. Tell the guest what happened.
  if (!text) {
    setReviewStatus(MSG_WRITE);
  } else if (copying) {
    return copying.then(() => setReviewStatus(MSG_COPIED), () => setReviewStatus(MSG_NOT_COPIED));
  } else {
    setReviewStatus(copiedNow ? MSG_COPIED : MSG_NOT_COPIED);
  }
}

const reviewButton = document.getElementById("review-btn");
if (reviewButton) reviewButton.addEventListener("click", openGoogleReview);
