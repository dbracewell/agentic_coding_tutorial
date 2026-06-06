const form = document.querySelector("#sentence-form");
const sentenceInput = document.querySelector("#sentence-input");
const loadingStatus = document.querySelector("#loading-status");
const successStatus = document.querySelector("#success-status");
const errorStatus = document.querySelector("#error-status");
const sentimentResult = document.querySelector("#sentiment-result");
const sentimentEmoji = document.querySelector("#sentiment-emoji");
const sentimentLabel = document.querySelector("#sentiment-label");
const sentimentConfidence = document.querySelector("#sentiment-confidence");

const emojiByLabel = {
  positive: "🙂",
  neutral: "😐",
  negative: "🙁",
};

const hideStatuses = () => {
  loadingStatus.hidden = true;
  successStatus.hidden = true;
  errorStatus.hidden = true;
  errorStatus.textContent = "";
};

const clearResult = () => {
  sentimentResult.hidden = true;
  sentimentResult.dataset.sentiment = "";
  sentimentEmoji.textContent = "";
  sentimentLabel.textContent = "";
  sentimentConfidence.textContent = "";
};

const showResult = (label, confidence) => {
  const emoji = emojiByLabel[label] ?? "🧠";

  sentimentResult.hidden = false;
  sentimentResult.dataset.sentiment = label;
  sentimentEmoji.textContent = emoji;
  sentimentLabel.textContent = `Sentiment: ${label}`;

  if (typeof confidence === "number") {
    sentimentConfidence.textContent = `Confidence: ${(confidence * 100).toFixed(1)}%`;
  } else {
    sentimentConfidence.textContent = "Confidence: N/A";
  }
};

const setLoading = () => {
  hideStatuses();
  loadingStatus.hidden = false;
};

const setSuccess = (message) => {
  hideStatuses();
  successStatus.textContent = message;
  successStatus.hidden = false;
};

const setError = (message) => {
  hideStatuses();
  errorStatus.textContent = message;
  errorStatus.hidden = false;
};

const handleSubmit = async (event) => {
  event.preventDefault();

  const sentence = sentenceInput.value.trim();

  if (!sentence) {
    clearResult();
    setError("Please enter a sentence before submitting.");
    return;
  }

  try {
    clearResult();
    setLoading();

    const response = await fetch("/api/sentiment", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ sentence }),
    });

    const payload = await response.json();

    if (!response.ok) {
      const errorMessage =
        typeof payload?.detail === "string"
          ? payload.detail
          : "Request failed. Please try again.";
      setError(errorMessage);
      return;
    }

    const label = payload?.label;
    const confidence = payload?.confidence;

    if (typeof label !== "string") {
      setError("Unexpected response from server.");
      return;
    }

    showResult(label, typeof confidence === "number" ? confidence : null);
    setSuccess(`Sentence submitted successfully. Detected sentiment: ${label}.`);
  } catch (error) {
    console.error(error);
    clearResult();
    setError("Could not reach the backend. Please try again.");
  }
};

if (form instanceof HTMLFormElement) {
  form.addEventListener("submit", handleSubmit);
}
