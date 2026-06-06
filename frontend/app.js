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

const setSuccess = () => {
  hideStatuses();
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

    // Placeholder no-op call for future backend sentiment endpoint integration.
    await Promise.resolve();

    setSuccess();
  } catch (error) {
    console.error(error);
    setError("Something went wrong while submitting. Please try again.");
  }
};

if (form instanceof HTMLFormElement) {
  form.addEventListener("submit", handleSubmit);
}
