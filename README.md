# Aggrosoft Fernwartung

Kundenclient auf Basis von RustDesk OSS für ausdrücklich freigegebene Fernwartungssitzungen.

## Server

- ID-Server: `remote.aggrosoft.de:21116`
- Relay: `remote.aggrosoft.de:21117`
- API: nicht verwendet
- Öffentlicher Serverschlüssel: `9J3m89lVE2gQXoVVkYBuC0IhNlpnZcLTV1ySFYjNTvg=`

## Anforderungen

- Windows x64, portabel, ohne erforderliche Installation.
- Native RustDesk-Funktionen und Sicherheitseinstellungen bleiben erhalten. Der Kunde startet die Anwendung und genehmigt die einzelne Sitzung. Keine automatische Installation, keine permanenten Zugangsdaten, kein unbeaufsichtigter Zugang im Kundenclient.
- Keine Konfiguration über den Dateinamen.
- Branding: offizielles Aggrosoft-Logo, Original-Emblem als App-Icon, Website-Farben; die Herkunft aus RustDesk bleibt sichtbar.
- Ausschließlich ein überprüfter Build wird für Kunden bereitgestellt. Vor einer Veröffentlichung müssen der tatsächliche Server, die Sitzungsfreigabe und das Beenden des Zugriffs geprüft werden.

## Upstream

[RustDesk OSS](https://github.com/rustdesk/rustdesk) · [Build-Dokumentation](https://rustdesk.com/docs/en/dev/build/)

RustDesk ist AGPL-3.0-lizenziert. Bei Bereitstellung eines modifizierten Clients müssen die entsprechenden Lizenz- und Quellcodepflichten erfüllt werden. Originalhinweise bleiben erhalten.

## Build und Updates

- `Windows test build` startet automatisch bei Änderungen an `branding/` oder dem Windows-Workflow auf `main`. Manuelle Wiederholung bleibt möglich. Der Testbuild verwendet RustDesk 1.5.4, ist unsigned und wird nicht automatisch an Kunden verteilt.
- `Publish verified customer release` aktualisiert die Downloadseite automatisch nach Prüfung eines veröffentlichten, stabilen, unveränderlichen Releases und einer gültigen Authenticode-Signatur des konfigurierten Herausgebers. Die Seite verlinkt das geprüfte Release direkt; kein Upload nach Helsinki. Einmalige Konfiguration und Voraussetzungen: `remote-download/README.md`.
- `branding/apply.py` erzeugt die visuellen Assets und passt ausschließlich die Darstellung an. Der Build liest das eingecheckte Original aus `branding/aggrosoft-logo.png` und erwartet eine PNG mit 953 × 225 Pixeln. Fehlt die Datei, schlägt der Build bewusst fehl; es gibt keinen externen Download und keinen URL-Fallback.
- `Check upstream RustDesk release` prüft montags und auf manuellen Aufruf, ob ein neuer stabiler Upstream-Release verfügbar ist. Eine Abweichung wird als fehlgeschlagener Check gemeldet. Es wird nichts automatisch gebaut, verteilt oder auf Kundengeräten installiert.
- Bei neuer Version: Release Notes und Upstream-Build-Abhängigkeiten prüfen, Quellversion/Build-Pin aktualisieren, Testbuild durchführen und erst nach Freigabe veröffentlichen.
- Der Upstream-Updatehinweis bleibt sichtbar und öffnet `https://remote.aggrosoft.de/`, die eigene Aggrosoft-Downloadseite, statt den Standardclient herunterzuladen oder zu installieren. Der Changelog verweist weiterhin auf den Upstream.
- Vor Kundenfreigabe: saubere Windows-VM, korrekte Serververbindung, Sitzungsfreigabe und Beendigung testen, Light/Dark-Design und Windows-Dateieigenschaften prüfen. Alle ausgelieferten ausführbaren Dateien mit einer vertrauenswürdigen Authenticode-Signatur versehen, Lizenzhinweise und korrespondierenden Quellcode bereitstellen. Der aktuelle Testbuild ist unsigned; Windows kann deshalb eine Publisher-/SmartScreen-Warnung anzeigen. Eine gültige Signatur identifiziert den Herausgeber, garantiert aber nicht das sofortige Ausbleiben von SmartScreen-Warnungen. Windows-Schutzfunktionen bleiben aktiv.

## Status

Branding, lokale Logo-PNG und Upstream-Check sind vorbereitet. Die gebrandete Windows-EXE muss noch gebaut und getestet werden.
