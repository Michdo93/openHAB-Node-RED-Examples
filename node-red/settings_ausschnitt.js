// Ausschnitt aus ~/.node-red/settings.js (Kapitel 3 und 19)
// Die Zeilen in der vorhandenen Datei suchen, die beiden Schrägstriche // davor
// entfernen und die Werte anpassen. Danach Node-RED neu starten.

module.exports = {
    // Schlüssel für die gespeicherten Zugangsdaten (z. B. den openHAB-Token).
    // Einmal festlegen und nie wieder ändern – sonst sind die Zugangsdaten weg.
    credentialSecret: "ein-langer-eigener-satz-nur-fuer-diesen-rechner",

    // Anmeldung für den Editor
    adminAuth: {
        type: "credentials",
        users: [{
            username: "admin",
            // Ergebnis von:  node-red admin hash-pw
            password: "$2y$08$UBe4YErxM943mnbBqi.UNuNQwVb/CYDD8GM6.xBGsi4aFZWX72K6m",
            permissions: "*"
        }]
    },

    // Port des Editors und der Dashboards
    uiPort: process.env.PORT || 1880,

    // Kapitel 19: zwei Kontext-Speicher – "default" im Arbeitsspeicher,
    // "datei" auf der Festplatte (überlebt Neustarts, schreibt alle 30 s)
    contextStorage: {
        default: { module: "memory" },
        datei: { module: "localfilesystem" }
    },
};
