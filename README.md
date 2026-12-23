# Lumo

Lumo ist die Lern-App des Abendgymnasiums Linz. Diese Testversion 0.1 kann:

- Anmeldung mit dem Microsoft-Schulkonto (Entra ID, nur eigener Mandant)
- Kursbeitritt per Code, Link (`#beitritt-CODE`) oder QR-Code (`#kurse`)

Adresse: https://abendgym-lumo.github.io/lumo/

## Aufbau
- `config.js`: Client-/Mandanten-ID und Kursliste
- `app.js`: Anmeldung (MSAL Browser v5, Redirect-Flow mit Redirect-Bridge) und Ansichten
- `vendor/`: msal-browser 5.32.0, msal-redirect-bridge, qrcode-generator 1.4.4 (lokal gehostet, kein CDN)

Daten liegen in der SharePoint-Liste „LumoDaten“ auf /sites/Lumo (Studierende sehen nur eigene Zeilen, Lehrkräfte alles).

## Physik
`physik.html` wird aus dem Claude-Prototyp gebaut: `python3 tools/build_physik.py PFAD/prototyp.html`.
Die Anmeldung kommt aus Lumo (`localStorage["lumo.sitzung"]`). Daten liegen vorerst im Browser.

## Angabenskriptum
`tools/skript.js` und `tools/skript.css` bauen aus einem Lernpfad oder Aufgabenpaket ein A4-Skriptum zum Ausdrucken (Angaben mit Nummern, Platz zum Rechnen, Merksätze). `build_physik.py` setzt beide ein, `mathe.html` erbt sie.
