// Google review helper. Nothing is stored or sent by this site:
// the guest writes and posts the review in their own Google account.
const REVIEW_URL = "https://search.google.com/local/writereview?placeid=ChIJ73lR8aSFXjkRc7q1AyWKGjk";

function setReviewStatus(message) {
  const status = document.getElementById("review-status");
  if (status) status.textContent = message;
}

function openGoogleReview(event) {
  if (event) event.preventDefault();
  // Open first, synchronously, so popup blockers allow it.
  window.open(REVIEW_URL, "_blank", "noopener");

  const box = document.getElementById("review-text");
  const text = box ? box.value.trim() : "";
  const askToWrite = "Google is open in a new tab. Please write your review there and tap Post.";

  if (!text) {
    setReviewStatus(askToWrite);
    return;
  }
  if (!(navigator.clipboard && navigator.clipboard.writeText)) {
    setReviewStatus("Google is open in a new tab. Please copy your text and paste it into the Google review box.");
    return;
  }
  return navigator.clipboard.writeText(text).then(
    () => setReviewStatus("Your review is copied. Paste it in the Google window and tap Post. Thank you!"),
    () => setReviewStatus(askToWrite),
  );
}

const reviewButton = document.getElementById("review-btn");
if (reviewButton) reviewButton.addEventListener("click", openGoogleReview);
