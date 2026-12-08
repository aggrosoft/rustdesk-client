# Aggrosoft Remote — gemeinsamer Coolify-Stack

Der Compose-Stack im Repository-Root betreibt den RustDesk-OSS-ID-Server (`hbbs`), Relay (`hbbr`) und die Nginx-Downloadseite (`download`).

## Coolify

- Private GitHub Repository: `aggrosoft/rustdesk-client`
- Branch: `main`
- Build Pack: Docker Compose
- Base Directory: `/`
- Compose file: `/compose.yaml`
- Domain ausschließlich für den Service `download`: `https://remote.aggrosoft.de`, interner Port 80
- Die Dienste `hbbs` und `hbbr` benötigen keine HTTP-Domain.

Wenn der bisherige Teststack noch läuft, vor dem Start stoppen, weil die TCP-/UDP-Ports sonst bereits belegt sind. Nicht dessen Datenträger löschen.

Docker/Coolify verwaltet die Named Volumes `rustdesk-data` (gemeinsame RustDesk-Daten inklusive Schlüssel) und `downloads-data` (freigegebene Downloads, für Nginx read-only). Beide Volumes bleiben bei normalen Redeployments erhalten und müssen in die Backups aufgenommen werden. Es sind keine Host-Verzeichnisse vorzugeben. Die tatsächlichen Volume-Namen zeigt Coolify unter Persistent Storage oder Docker im jeweiligen Container-Inspect an.

Bei einem frischen Testsetup erzeugt RustDesk neue Schlüssel. Den öffentlichen Schlüssel per `docker cp <hbbs-container>:/root/id_ed25519.pub /tmp/rustdesk.pub` auslesen und im Testclient/-build übernehmen. Der private Schlüssel verbleibt im Volume.

DNS, Proxmox-DNAT und Hetzner-Firewall (TCP 21115–21117, UDP 21116) sind unverändert. HTTPS läuft separat über Coolify/Traefik.

## Freigegebener Download

Die Website zeigt keinen aktiven Download an, solange `Aggrosoft-Fernwartung.exe` nicht vorhanden ist. Nur eine geprüfte und vertrauenswürdig signierte Veröffentlichung manuell unter diesem Namen im Volume `downloads-data` ablegen. Keine automatische Veröffentlichung von Testbuilds. Die statische Website prüft nur die Verfügbarkeit; die Signatur- und Freigabeprüfung ist Aufgabe des Herausgebers. Den tatsächlichen Namen und Mountpoint des Downloadvolumes auf dem Deploymentserver mit `docker inspect <download-container>` bzw. `docker volume inspect <volume-name>` ermitteln. Nur die freigegebene Datei ablegen, nicht die Verzeichnisrechte für den Container lockern.

Nach Deployment zuerst den HTTPS-Aufruf, die Download-Verfügbarkeit und einen externen Verbindungsversuch prüfen. Erst danach im Kundenclient auf die eigene Downloadseite verlinken.
