# Aggrosoft Remote — gemeinsamer Coolify-Stack

Der Compose-Stack im Repository-Root betreibt den RustDesk-OSS-ID-Server (`hbbs`), Relay (`hbbr`) und die Nginx-Downloadseite (`download`).

## Coolify

- GitHub Repository: `aggrosoft/rustdesk-client`
- Branch: `main`
- Build Pack: Docker Compose
- Base Directory: `/`
- Compose file: `/compose.yaml`
- Domain ausschließlich für den Service `download`: `https://remote.aggrosoft.de`, interner Port 80
- Die Dienste `hbbs` und `hbbr` benötigen keine HTTP-Domain.

Wenn der bisherige Teststack noch läuft, vor dem Start stoppen, weil die TCP-/UDP-Ports sonst bereits belegt sind. Nicht dessen Datenträger löschen.

Docker/Coolify verwaltet die Named Volumes `rustdesk-data` (gemeinsame RustDesk-Daten inklusive Schlüssel) und `downloads-data` (bisheriges Downloadvolume, weiterhin read-only und nicht mehr öffentlich ausgeliefert). Beide Volumes bleiben bei normalen Redeployments erhalten. Das RustDesk-Datenvolume muss in die Backups aufgenommen werden. Es sind keine Host-Verzeichnisse vorzugeben. Die tatsächlichen Volume-Namen zeigt Coolify unter Persistent Storage oder Docker im jeweiligen Container-Inspect an.

Bei einem frischen Testsetup erzeugt RustDesk neue Schlüssel. Den öffentlichen Schlüssel per `docker cp <hbbs-container>:/root/id_ed25519.pub /tmp/rustdesk.pub` auslesen und im Testclient/-build übernehmen. Der private Schlüssel verbleibt im Volume.

DNS, Proxmox-DNAT und Hetzner-Firewall (TCP 21115–21117, UDP 21116) sind unverändert. HTTPS läuft separat über Coolify/Traefik.

## Automatischer Kundendownload

Die Website liest ausschließlich den öffentlichen, von der Release-Pipeline erzeugten Freigabestand aus `remote-download/release.json` auf `main`. Sie verlinkt das zugehörige GitHub-Release direkt; kein Hochladen nach Helsinki und kein manueller Redeploy je Release. Das bisherige Downloadvolume wird nicht mehr öffentlich ausgeliefert und bleibt zur Datenerhaltung bestehen.

Einmalig in GitHub Repository-Einstellungen unter Releases die Unveränderlichkeit neuer Releases einschalten und unter Secrets and variables → Actions → Variables `RELEASE_SIGNER_THUMBPRINT` mit dem Fingerabdruck des freigegebenen Codesignatur-Zertifikats anlegen. Bei Zertifikatswechsel aktualisieren. Der Fingerabdruck ist öffentlich, kein privater Schlüssel.

Der Workflow `Publish verified customer release` startet nach erfolgreichem Windows-Build auf `main`, sobald der freigegebene Zertifikatsfingerabdruck konfiguriert ist. Er prüft die Signatur des Artefakts, erstellt das GitHub-Release mit der EXE und überprüft anschließend das immutable Release und dessen SHA-256. Erst danach wird der Manifest-Stand auf `main` aktualisiert. Ein manueller Wiederholungsaufruf mit Build-ID oder Release-Tag ist möglich. Unsigned Testbuilds werden nicht veröffentlicht. Die Signaturerstellung selbst ist noch nicht konfiguriert. Bei Versionswechsel muss der Workflow-Run-Trigger der neuen Build-Workflow-Bezeichnung entsprechen.

Nach dem erstmaligen Redeploy die HTTPS-Seite prüfen. Bei späteren Freigaben kann es durch GitHubs Raw-CDN einige Minuten bis zur Anzeige des Links dauern.
