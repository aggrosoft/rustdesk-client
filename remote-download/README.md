# Downloadseite remote.aggrosoft.de

Coolify: Git-Repository `aggrosoft/rustdesk-client`, Branch `remote-download-site` (nach Merge: main), Build Pack Dockerfile, Base Directory `/`, Dockerfile Location `/remote-download/Dockerfile`, Ports Exposes `80`, Domain `https://remote.aggrosoft.de`.

Auf dem Deploymentserver ein separates Verzeichnis `/srv/aggrosoft-remote/downloads` anlegen und in Coolify als Directory Mount mit Destination `/srv/downloads` hinterlegen. Die Website benötigt keine Schreibrechte auf den Downloads. Wenn möglich, Read-only-Mount verwenden.

Die Website zeigt keinen aktiven Download an, solange `Aggrosoft-Fernwartung.exe` nicht vorhanden ist. Nur eine geprüfte und vertrauenswürdig signierte Veröffentlichung manuell unter diesem Namen ablegen. Keine automatische Veröffentlichung von Testbuilds. Die statische Website prüft nur die Verfügbarkeit, nicht die Signatur; die Freigabeprüfung ist Aufgabe des Herausgebers.

DNS und RustDesk-TCP/UDP-Weiterleitungen bleiben unverändert. HTTPS läuft über Coolify/Traefik. Nach Deployment den HTTPS-Aufruf und die Download-Verfügbarkeit prüfen, bevor der Client-Update-Link geändert wird.
