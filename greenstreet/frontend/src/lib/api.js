export class OfflineRequestError extends Error {
  constructor(message) {
    super(message);
    this.name = "OfflineRequestError";
  }
}

export async function apiFetch(
  url,
  options = {},
  offlineMessage =
    "You are currently offline. Please reconnect to the internet and try again."
) {
  if (!navigator.onLine) {
    const error = new OfflineRequestError(offlineMessage);

    window.dispatchEvent(
      new CustomEvent("greenstreet:offline-error", {
        detail: { message: offlineMessage }
      })
    );

    throw error;
  }

  try {
    return await fetch(url, options);
  } catch (error) {
    // navigator.onLine can change while a request is in progress.
    if (!navigator.onLine) {
      const offlineError = new OfflineRequestError(offlineMessage);

      window.dispatchEvent(
        new CustomEvent("greenstreet:offline-error", {
          detail: { message: offlineMessage }
        })
      );

      throw offlineError;
    }

    // The browser may report a failed request even when navigator.onLine
    // is true (for example, if the backend is unavailable). Preserve that
    // error so the caller can show its normal connection-failure message.
    throw error;
  }
}