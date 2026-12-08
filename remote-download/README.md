# Aggrosoft Remote — gemeinsamer Coolify-Stack

Der Compose-Stack im Repository-Root betreibt den RustDesk-OSS-ID-Server (`hbbs`), Relay (`hbbr`) und die Nginx-Downloadseite (`download`).

## Coolify

- Private GitHub Repository: `aggrosoft/rustdesk-client`
- Branch: `remote-download-site` (nach dem Merge: `main`)
- Build Pack: Docker Compose
- Base Directory: `/`
- Compose file: `/compose.yaml`
- Domain ausschließlich für den Service `download`: `https://remote.aggrosoft.de`, interner Port 80
- Die Dienste `hbbs` und `hbbr` benötigen keine HTTP-Domain.

Wenn der bisherige Teststack noch läuft, vor dem Start stoppen, weil die TCP-/UDP-Ports sonst bereits belegt sind. Nicht dessen Datenträger löschen.

Der Host speichert RustDesk-Daten inklusive Schlüsseln unter `/srv/aggrosoft-remote/rustdesk`. Downloads liegen unter `/srv/aggrosoft-remote/downloads` und sind für Nginx nur lesbar. Die beiden dedizierten Verzeichnisse werden bei Bedarf durch die Compose-Mounts angelegt. Sie müssen in die Backups aufgenommen werden.

Bei einem frischen Testsetup erzeugt RustDesk neue Schlüssel. Den öffentlichen Schlüssel aus `/srv/aggrosoft-remote/rustdesk/id_ed25519.pub` auslesen und im Testclient/-build übernehmen. Der private Schlüssel bleibt auf dem Host.

DNS, Proxmox-DNAT und Hetzner-Firewall (TCP 21115–21117, UDP 21116) sind unverändert. HTTPS läuft separat über Coolify/Traefik.

## Freigegebener Download

Die Website zeigt keinen aktiven Download an, solange `Aggrosoft-Fernwartung.exe` nicht vorhanden ist. Nur eine geprüfte und vertrauenswürdig signierte Veröffentlichung manuell unter diesem Namen in `/srv/aggrosoft-remote/downloads` ablegen. Keine automatische Veröffentlichung von Testbuilds. Die statische Website prüft nur die Verfügbarkeit; die Signatur- und Freigabeprüfung ist Aufgabe des Herausgebers.

Nach Deployment zuerst den HTTPS-Aufruf, die Download-Verfügbarkeit und einen externen Verbindungsversuch prüfen. Erst danach im Kundenclient auf die eigene Downloadseite verlinken.
