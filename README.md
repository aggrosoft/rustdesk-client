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
- Branding: offizielles Aggrosoft-Logo, kompakter Monitor/A-App-Icon, Website-Farben; die Herkunft aus RustDesk bleibt sichtbar.
- Ausschließlich ein überprüfter Build wird für Kunden bereitgestellt. Vor einer Veröffentlichung müssen der tatsächliche Server, die Sitzungsfreigabe und das Beenden des Zugriffs geprüft werden.

## Upstream

[RustDesk OSS](https://github.com/rustdesk/rustdesk) · [Build-Dokumentation](https://rustdesk.com/docs/en/dev/build/)

RustDesk ist AGPL-3.0-lizenziert. Bei Bereitstellung eines modifizierten Clients müssen die entsprechenden Lizenz- und Quellcodepflichten erfüllt werden. Originalhinweise bleiben erhalten.

## Build und Updates

- `Windows test build` ist ein manuell gestarteter, unsigned Testbuild mit fest auf RustDesk 1.5.0 gesetzter Quellversion.
- `branding/apply.py` erzeugt die visuellen Assets und passt ausschließlich die Darstellung an. Der Build liest das eingecheckte Original aus `branding/aggrosoft-logo.png` und erwartet eine PNG mit 953 × 225 Pixeln. Fehlt die Datei, schlägt der Build bewusst fehl; es gibt keinen externen Download und keinen URL-Fallback.
- `Check upstream RustDesk release` prüft montags und auf manuellen Aufruf, ob ein neuer stabiler Upstream-Release verfügbar ist. Eine Abweichung wird als fehlgeschlagener Check gemeldet. Es wird nichts automatisch gebaut, verteilt oder auf Kundengeräten installiert.
- Bei neuer Version: Release Notes und Upstream-Build-Abhängigkeiten prüfen, Quellversion/Build-Pin aktualisieren, Testbuild durchführen und erst nach Freigabe veröffentlichen.
- Die normale RustDesk-Updateanzeige wird nicht verändert. Einen offiziellen Standardclient nicht als Ersatz für die individuell konfigurierte Kunden-EXE verteilen.
- Vor Kundenfreigabe: saubere Windows-VM, korrekte Serververbindung, Sitzungsfreigabe und Beendigung testen, Light/Dark-Design und Windows-Dateieigenschaften prüfen. Signatur, Lizenzhinweise und korrespondierenden Quellcode bereitstellen.

## Status

Branding und Upstream-Check sind vorbereitet; die lokale Logo-PNG muss noch eingecheckt werden. Die gebrandete Windows-EXE muss anschließend gebaut und getestet werden.
