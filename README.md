# openHAB-Node-RED-Examples

Flows, Items und Einstellungen zum Buch **„openHAB & Node-RED – Regeln, Dashboards und Verbindungen zu anderen Systemen visuell programmieren – auch ohne Programmierkenntnisse“** von Michael Christian Dörflinger.

Alle Flows nutzen die Nodes aus [node-red-contrib-openhab5](https://flows.nodered.org/node/node-red-contrib-openhab5) (openHAB 5 und 4) und das [FlowFuse Dashboard 2](https://flows.nodered.org/node/@flowfuse/node-red-dashboard).

## Voraussetzungen

- openHAB 5 (oder 4) mit einem API-Token
- das virtuelle Haus aus [openHAB-Virtual-Smart-Home](https://github.com/Michdo93/openHAB-Virtual-Smart-Home)
- für die Thing-Beispiele (Kapitel 9 und 12) das Virtual Device Binding
- Node.js ab 22 und Node-RED 5
- für Kapitel 21 und 23: ein MQTT-Broker (z. B. Mosquitto)

## Installation

1. `openhab-conf/items/nodered.items` nach `$OPENHAB_CONF/items/` und
   `openhab-conf/things/nodered.things` nach `$OPENHAB_CONF/things/` kopieren
   (für Kapitel 17 zusätzlich `openhab-conf/rules/keller.rules` nach `$OPENHAB_CONF/rules/`).
2. Für Kapitel 16 die Regeln des virtuellen Hauses abschalten, die Node-RED übernimmt
   (alle außer „Startwerte“ und „Uhrzeit“):
   `python3 openhab-conf/regeln_auskommentieren.py $OPENHAB_CONF/rules/virtuelles_haus.rules`
   – das Skript legt vorher eine Sicherung `.bak` an.
3. In Node-RED über *Menü → Palette verwalten → Installation* die Pakete
   `node-red-contrib-openhab5`, `node-red-contrib-cron-plus` und
   `@flowfuse/node-red-dashboard` installieren.
4. Einen Flow über *Menü → Importieren* einlesen. Die sieben Dateien `kapitel16_vh*.json`
   gehören zusammen (der Zustandsspiegel `vh0` wird von den anderen gebraucht).
5. Die Konfigurations-Node **openHAB** öffnen, URL anpassen und den API-Token eintragen.
   Tokens und Passwörter werden nie exportiert und stehen in keiner Datei dieses Repos.
6. Deploy.

## Inhalt

| Kapitel | Datei | Inhalt |
|---|---|---|
| 3 | `node-red/settings_ausschnitt.js` | Editor absichern, `credentialSecret`, Kontext-Speicher |
| 3 | `node-red/nodered.service` | Node-RED als systemd-Dienst (Autostart) |
| 4 | `flows/kapitel04_hallo.json` | erster Flow: inject, change, debug |
| 5 | `openhab-conf/items/nodered.items` | zusätzliche Items |
| 5 | `openhab-conf/things/nodered.things` | virtuelle Geräte für Thing-Trigger |
| 5 | `openhab-conf/regeln_auskommentieren.py` | Regeln des virtuellen Hauses an Node-RED übergeben |
| 7 | `flows/kapitel07_beobachten.json` | Items beobachten (`openhab5 in`) |
| 8 | `flows/kapitel08_schalten.json` | Command, Abfrage (`openhab5 get`), Update |
| 9 | `flows/kapitel09_things.json` | Things, Channels, System, Events |
| 10 | `flows/kapitel10_regeln.json` | openHAB-Regeln steuern, Gesundheitscheck |
| 11 | `flows/kapitel11_zeit.json` | inject, cron-plus, `openhab5 time` |
| 12 | `flows/kapitel12_trigger.json` | alle Trigger von openHAB-Regeln als Flow |
| 13 | `flows/kapitel13_bewegungslicht.json` | Licht bei Bewegung, aus nach einer Minute |
| 14 | `flows/kapitel14_bedingungen.json` | Automatik, Helligkeit, nachts gedimmt, täglich 22 Uhr |
| 14 | `flows/kapitel14_schleifen.json` | Fallunterscheidung, drei Arten von Schleifen |
| 15 | `flows/kapitel15_ablauf.json` | ein Trigger – zwei Regeln, parallel, nacheinander, Regel ein/aus, Links |
| 16 | `flows/kapitel16_vh0_zustaende.json` … `vh6_garage.json` | alle 22 Regeln des virtuellen Hauses |
| 17 | `openhab-conf/rules/keller.rules` | die Regel aus Kapitel 13 in Rules DSL |
| 18 | `flows/kapitel18_debug.json` | Nachrichten, Debug, Status, Log |
| 19 | `flows/kapitel19_kontext.json` | Kontext, der einen Neustart überlebt |
| 20 | `flows/kapitel20_subflow.json` | Subflow „Nachlauflicht“ mit Parametern |
| 21 | `flows/kapitel21_fehler.json` | catch, status, Wiederholen, filter, Drosseln |
| 22 | `flows/kapitel22_dashboard.json` | Dashboard: Schalter, Temperaturanzeige, Verlauf, „Alles aus“ |
| 23 | `flows/kapitel23_mqtt.json` | MQTT: Sensor, Steckdose, Gateway mit Whitelist, Zustände mit Retain, Last Will |
| 24 | `flows/kapitel24_webhook.json` | Webhook `POST /klingel` und Rätsel-Datei |
| – | `werkzeuge/oh.sh` | Commands, Updates und Abfragen von der Konsole |

`werkzeuge/oh.sh` liest Adresse und Token aus den Umgebungsvariablen `OPENHAB_URL` und
`OPENHAB_TOKEN`:

```bash
export OPENHAB_URL=http://openhab:8080
export OPENHAB_TOKEN=oh.dein-token…
werkzeuge/oh.sh cmd Flur_Licht ON
```

Das Passwort in `settings_ausschnitt.js` ist ein Beispiel (`beispiel-passwort`) – erzeuge deinen eigenen Hash mit `node-red admin hash-pw`.

## Unterstützen

Wenn dir das Buch oder die Beispiele helfen, freue ich mich über einen Kaffee:
[buymeacoffee.com/Michdo93](https://buymeacoffee.com/Michdo93)

## Lizenz

MIT – siehe [LICENSE](LICENSE).
