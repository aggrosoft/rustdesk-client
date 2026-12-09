(async () => {
  const link = document.getElementById("download");
  const status = document.getElementById("status");
  const manifestUrl = "https://raw.githubusercontent.com/aggrosoft/rustdesk-client/main/remote-download/release.json";
  try {
    const response = await fetch(manifestUrl, { cache: "no-store", credentials: "omit" });
    if (!response.ok) throw new Error("Release manifest unavailable");
    const release = await response.json();
    if (release.available !== true ||
        typeof release.tag !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$/.test(release.tag) ||
        typeof release.sha256 !== "string" || !/^[a-f0-9]{64}$/.test(release.sha256) ||
        typeof release.signerThumbprint !== "string" || !/^[A-F0-9]{40}$/.test(release.signerThumbprint)) {
      throw new Error("No approved release");
    }
    link.href = "https://github.com/aggrosoft/rustdesk-client/releases/download/" + encodeURIComponent(release.tag) + "/Aggrosoft-Fernwartung.exe";
    status.textContent = "Freigegebener Client verfügbar · " + release.tag;
    link.hidden = false;
    return;
  } catch (_) {
    // Fail closed: never offer an unsigned test artifact or outdated local file.
  }
  status.textContent = "Der Download ist noch nicht verfügbar. Bitte wenden Sie sich an unseren Support.";
})();
