# openHAB-Node-RED-Examples

Flows, Items und Einstellungen zum Buch **„openHAB & Node-RED – Regeln, Dashboards und Verbindungen zu anderen Systemen visuell programmieren – auch ohne Programmierkenntnisse“** von Michael Christian Dörflinger.

Alle Flows nutzen die Nodes aus [node-red-contrib-openhab5](https://flows.nodered.org/node/node-red-contrib-openhab5) (openHAB 5 und 4) und das [FlowFuse Dashboard 2](https://flows.nodered.org/node/@flowfuse/node-red-dashboard).

## Voraussetzungen

- openHAB 5 (oder 4) mit einem API-Token
- das virtuelle Haus aus [openHAB-Virtual-Smart-Home](https://github.com/Michdo93/openHAB-Virtual-Smart-Home)
- Node.js ab 22 und Node-RED 5
- für Kapitel 10: ein MQTT-Broker (z. B. Mosquitto)

## Installation

1. `openhab-conf/items/nodered.items` nach `$OPENHAB_CONF/items/` kopieren
   (für Kapitel 8 zusätzlich `openhab-conf/rules/keller.rules` nach `$OPENHAB_CONF/rules/`).
2. In Node-RED über *Menü → Palette verwalten → Installation* die Pakete
   `node-red-contrib-openhab5` und `@flowfuse/node-red-dashboard` installieren.
3. Einen Flow über *Menü → Import* einlesen.
4. Die Konfigurations-Node **openHAB** öffnen, URL anpassen und den API-Token eintragen.
   Tokens und Passwörter werden nie exportiert und stehen in keiner Datei dieses Repos.
5. Deploy.

## Inhalt

| Kapitel | Datei | Inhalt |
|---|---|---|
| 2 | `node-red/settings_ausschnitt.js` | Editor mit Passwort absichern, `credentialSecret` |
| 3 | `flows/kapitel03_hallo.json` | erster Flow: inject, change, debug |
| 4 | `flows/kapitel04_beobachten.json` | Items beobachten (`openhab5 in`) |
| 5 | `flows/kapitel05_schalten.json` | Command, Abfrage (`openhab5 get`), Update |
| 6 | `flows/kapitel06_bewegungslicht.json` | Licht bei Bewegung, aus nach einer Minute |
| 7 | `flows/kapitel07_bedingungen.json` | Automatik, Helligkeit, nachts gedimmt, täglich 22 Uhr |
| 8 | `openhab-conf/rules/keller.rules` | dieselbe Regel in Rules DSL |
| 9 | `flows/kapitel09_dashboard.json` | Dashboard: Schalter, Temperaturanzeige, Verlauf, „Alles aus“ |
| 10 | `flows/kapitel10_mqtt.json` | MQTT-Gateway: Sensor → openHAB, openHAB → Steckdose |
| 11 | `flows/kapitel11_webhook.json` | Webhook `POST /klingel` und Rätsel-Datei |
| 4–11 | `openhab-conf/items/nodered.items` | zusätzliche virtuelle Items |

Das Passwort in `settings_ausschnitt.js` ist ein Beispiel (`beispiel-passwort`) – erzeuge deinen eigenen Hash mit `node-red admin hash-pw`.

## Unterstützen

Wenn dir das Buch oder die Beispiele helfen, freue ich mich über einen Kaffee:
[buymeacoffee.com/Michdo93](https://buymeacoffee.com/Michdo93)

## Lizenz

MIT – siehe [LICENSE](LICENSE).
