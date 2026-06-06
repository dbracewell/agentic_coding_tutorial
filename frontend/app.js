const form = document.querySelector("#sentence-form");
const sentenceInput = document.querySelector("#sentence-input");
const loadingStatus = document.querySelector("#loading-status");
const successStatus = document.querySelector("#success-status");
const errorStatus = document.querySelector("#error-status");

const hideStatuses = () => {
  loadingStatus.hidden = true;
  successStatus.hidden = true;
  errorStatus.hidden = true;
  errorStatus.textContent = "";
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
    setError("Please enter a sentence before submitting.");
    return;
  }

  try {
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
    if (typeof label !== "string") {
      setError("Unexpected response from server.");
      return;
    }

    setSuccess(`Sentence submitted successfully. Detected sentiment: ${label}.`);
  } catch (error) {
    console.error(error);
    setError("Could not reach the backend. Please try again.");
  }
};

if (form instanceof HTMLFormElement) {
  form.addEventListener("submit", handleSubmit);
}
