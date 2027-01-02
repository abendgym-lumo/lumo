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

## Drucken: Skriptum, Mitschrift, Aufgabenblatt
`tools/skript.js` und `tools/skript.css` bauen aus einem Lernpfad drei A4-Fassungen (Skriptum mit Erklärungen, Mitschrift mit Fragen und Merksätzen, Aufgabenblatt nur mit Übungen), aus einem Aufgabenpaket ein Aufgabenblatt. `build_physik.py` setzt sie ein, `mathe.html` erbt sie.

Alles entsteht beim Drucken aus dem aktuellen Text des Lernpfads. Wird ein Lernpfad korrigiert, stimmt auch das Skriptum. `tools/skript_kurz.js` nennt nur Stellen, die auf Papier wegbleiben (`SK_KURZ`), und die Einstellungen für die Standbilder der Animationen (`SK_FOTO`). `node tools/skript_pruef.js` (läuft am Ende von `build_mathe.py` mit) meldet Kürzungen, deren Text es im Lernpfad nicht mehr gibt. Bis zur Anpassung druckt Lumo dort den neuen Text ungekürzt.

## Start & Infos
`tools/infos.js` und `tools/infos.css`: Einstieg für Studierende, Vorwort und Beurteilung (von der Lehrkraft bearbeitbar), Empfehlung „Papier oder online“ und eine Kurzanleitung, die nur Lehrkräfte sehen.

## Auf Angabe und Zeichnungen schreiben
`tools/stift.js` und `tools/stift.css`: Stift, Leuchtstift, Lineal, Rechteck und Radierer direkt auf Text und Zeichnungen, beim Präsentieren auf der ganzen Folie, sonst bei den Übungsaufgaben (auch für Studierende). Striche im Text hängen am nächsten Wort und wandern beim Umbruch mit, Striche auf Zeichnungen wachsen beim Vergrößern mit. Gespeichert wird wie bei der Schreibfläche.
