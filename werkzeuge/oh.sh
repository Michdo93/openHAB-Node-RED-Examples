#!/usr/bin/env bash
# oh.sh – kurze REST-Aufrufe an openHAB, um Flows auszuprobieren
#   oh.sh cmd <Item> <Wert>      Command senden      (wie sendCommand)
#   oh.sh upd <Item> <Wert>      State setzen        (wie postUpdate)
#   oh.sh get <Item>             State lesen
#   oh.sh thing <UID> true|false Thing aktivieren oder deaktivieren
# Adresse und Token kommen aus den Umgebungsvariablen:
#   export OPENHAB_URL=http://openhab:8080
#   export OPENHAB_TOKEN=oh.node-red.…
H="Authorization: Bearer $OPENHAB_TOKEN"
case $1 in
  cmd)   curl -s -X POST -H "$H" -H "Content-Type: text/plain" --data "$3" "$OPENHAB_URL/rest/items/$2" ;;
  upd)   curl -s -X PUT  -H "$H" -H "Content-Type: text/plain" --data "$3" "$OPENHAB_URL/rest/items/$2/state" ;;
  get)   curl -s -H "$H" "$OPENHAB_URL/rest/items/$2/state"; echo ;;
  thing) curl -s -o /dev/null -X PUT -H "$H" -H "Content-Type: text/plain" --data "$3" \
              "$OPENHAB_URL/rest/things/$2/enable" ;;
  *)     sed -n '2,9p' "$0" ;;
esac
