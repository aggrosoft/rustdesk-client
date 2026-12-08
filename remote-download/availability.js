(async () => {
  const link = document.getElementById("download");
  const status = document.getElementById("status");
  try {
    const result = await fetch(link.href, { method: "HEAD", cache: "no-store", credentials: "same-origin" });
    if (result.ok && Number(result.headers.get("content-length")) > 0) {
      status.textContent = "Freigegebener Client verfügbar.";
      link.hidden = false;
      return;
    }
  } catch (_) {
    // A missing or unavailable release is not offered as a download.
  }
  status.textContent = "Der Download ist noch nicht verfügbar. Bitte wenden Sie sich an unseren Support.";
})();
