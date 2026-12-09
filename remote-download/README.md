# Aggrosoft Remote — Coolify-Stack

Der Stack betreibt RustDesk OSS (`hbbs` und `hbbr`) und die Downloadseite via Nginx.

## Coolify

- Repository: `aggrosoft/rustdesk-client`
- Branch: `main`
- Build Pack: Docker Compose
- Compose Location: `/compose.yaml`
- HTTPS-Domain nur beim Service `download`: `https://remote.aggrosoft.de`, Port 80
- `hbbs` und `hbbr` benötigen keine HTTP-Domain.

Das gemeinsame Named Volume `rustdesk-data` enthält die Serverdaten und Schlüssel. Bei einem normalen Redeploy erhalten; keine Volume-Löschung. DNS und die bereits eingerichteten TCP-/UDP-Weiterleitungen bleiben unverändert.

## Download und Updates

Nginx liefert den unveränderten offiziellen RustDesk-Windows-x64-Client 1.5.4 unter `/download/rustdesk.exe` aus. Beim Docker-Build wird die EXE aus dem offiziellen Upstream-Release geladen und die veröffentlichte SHA-256-Prüfsumme geprüft. Ein falscher Hash bricht den Build ab. Der Download-Header setzt den von RustDesk unterstützten Dateinamen mit der ID-/Relay-Adresse und dem öffentlichen Serverschlüssel. Die EXE selbst wird nicht verändert; eine eventuell vorhandene Herstellersignatur bleibt erhalten.

Der Kunde behält den Dateinamen bei und startet die portable Originaldatei. Auf einem bereits eingerichteten RustDesk-Rechner können bestehende Einstellungen abweichen. Vor Kundenfreigabe auf einem frischen Windows-Rechner Verbindung über den eigenen Server und das Bestätigen/Beenden der Sitzung prüfen.

Keine eigene Kompilierung, keine eigenen binären Releases, kein Uploadvolume. Das bisherige Downloadvolume wird nicht mehr verwendet; vorhandene Daten werden durch diese Quellcodeänderung nicht gelöscht. Bei einem Upstream-Update Version und SHA-256 im Dockerfile sowie die Versionsanzeige und Quellverweise anpassen, dann einmal testen und redeployen. Der Versionscheck meldet neue stabile Releases.
