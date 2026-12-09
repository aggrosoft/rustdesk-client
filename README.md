# Aggrosoft Fernwartung

Selbst gehosteter RustDesk-OSS-Server und statische Kunden-Downloadseite. Der Windows-Client ist die unveränderte offizielle RustDesk-EXE; die Konfiguration wird über den Download-Dateinamen angegeben.

- ID-Server: `remote.aggrosoft.de:21116`
- Relay: `remote.aggrosoft.de:21117`
- API: nicht verwendet
- Öffentlicher Serverschlüssel: `9J3m89lVE2gQXoVVkYBuC0IhNlpnZcLTV1ySFYjNTvg=`

## Deployment

Coolify: Docker Compose aus `main`, Datei `/compose.yaml`. Siehe [Deployment-Anleitung](remote-download/README.md).

## Upstream

[RustDesk 1.5.4](https://github.com/rustdesk/rustdesk/releases/tag/1.5.4) · [Quellcode](https://github.com/rustdesk/rustdesk/tree/1.5.4) · AGPL-3.0. Das offizielle Release wird unverändert ausgeliefert; die Downloadseite verlinkt die Originalquellen.
