# Aggrosoft Fernwartung

Kundenclient auf Basis von RustDesk OSS für ausdrücklich freigegebene Fernwartungssitzungen.

## Server

- ID-Server: `remote.aggrosoft.de:21116`
- Relay: `remote.aggrosoft.de:21117`
- API: nicht verwendet
- Öffentlicher Serverschlüssel: `G97tMgy68zPBKIRcraELx323EKB2aU6Sm7QjyhcFtWo=`

## Anforderungen

- Windows x64, portabel, ohne erforderliche Installation.
- Native RustDesk-Funktionen und Sicherheitseinstellungen bleiben erhalten. Der Kunde startet die Anwendung und genehmigt die einzelne Sitzung. Keine automatische Installation, keine permanenten Zugangsdaten, kein unbeaufsichtigter Zugang im Kundenclient.
- Keine Konfiguration über den Dateinamen.
- Geplantes Branding: Aggrosoft Fernwartung, eigene freigegebene Logo-Dateien.
- Ausschließlich ein überprüfter Build wird für Kunden bereitgestellt. Vor einer Veröffentlichung müssen der tatsächliche Server, die Sitzungsfreigabe und das Beenden des Zugriffs geprüft werden.

## Upstream

[RustDesk OSS](https://github.com/rustdesk/rustdesk) · [Build-Dokumentation](https://rustdesk.com/docs/en/dev/build/)

RustDesk ist AGPL-3.0-lizenziert. Bei Bereitstellung eines modifizierten Clients müssen die entsprechenden Lizenz- und Quellcodepflichten erfüllt werden. Originalhinweise bleiben erhalten.

## Status

Konfiguration und Zielsetzung festgelegt; noch kein eigener Build verifiziert.
