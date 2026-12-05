"""Constantes pour l'intégration Poêle 4Fire."""

DOMAIN = "poele_4fire"
DEFAULT_NAME = "Poêle 4Heat (TiEmme) Wifi"
DEFAULT_HOST = "192.168.0.5"
DEFAULT_PORT = 80
SCAN_INTERVAL_SECONDS = 20

# Butées de température de consigne (sécurité logicielle Home Assistant)
MIN_TEMP = 10.0
MAX_TEMP = 25.0  # Bridage de sécurité à 25 °C (la carte mère accepte jusqu'à 40 °C)

CONF_HOST = "host"
CONF_PORT = "port"
CONF_NAME = "name"

# Jours de la semaine dans la trame principale (octet [14:16])
JOURS_SEMAINE = {
    1: "Lundi",
    2: "Mardi",
    3: "Mercredi",
    4: "Jeudi",
    5: "Vendredi",
    6: "Samedi",
    7: "Dimanche",
}

# Niveaux de puissance (registre 023f / 20575 : P1 à P5 puis Auto)
NIVEAUX_PUISSANCE = {
    1: "P1",
    2: "P2",
    3: "P3",
    4: "P4",
    5: "P5",
    6: "Auto",
    7: "Auto",
}

# Table officielle des états de fonctionnement TiEmme Elettronica / 4Fire (registre 30001)
ETATS_POELE = {
    0: "Éteint",
    1: "Contrôle / Préchauffage",
    2: "Allumage (Chargement)",
    3: "Stabilisation (Flamme)",
    4: "Allumage (Flamme)",
    5: "En chauffe (Travail)",
    6: "Modulation",
    7: "Extinction en cours",
    8: "Sécurité",
    9: "Alarme / Blocage",
    10: "Récupération allumage",
    11: "Veille (Standby)",
}

# Messages pour les états d'alarme de la télémétrie (code_etat 8 et 9) et détections contextuelles
ETATS_ALARMES = {
    8: (
        "Sécurité active",
        "Le poêle est en sécurité thermique ou de tirage.",
        "Attendez le refroidissement du poêle, vérifiez le brasier et le conduit.",
    ),
    9: (
        "Alarme / Arrêt d'urgence",
        "Une alarme a arrêté le poêle. Vérifiez le code exact sur l'écran du poêle (ex: Er12 Allumage, Er02 Tirage, Er01 Surchauffe).",
        "Consultez le code affiché sur l'écran du poêle (ErXX). Nettoyez le brasier si nécessaire puis réarmez l'alarme.",
    ),
    12: (
        "Er12 — Échec d'allumage",
        "La flamme n'a pas pris dans le délai imparti lors de la phase d'allumage (température des fumées restée basse).",
        "Vérifiez que le brasier est propre, que les granulés descendent bien et que la résistance d'allumage fonctionne.",
    ),
}

# Table de référence des codes erreurs TiEmme Elettronica / 4Fire (affichés sur l'écran LCD)
CODES_ERREURS = {
    0: (
        "Aucune erreur",
        "Le poêle fonctionne normalement.",
        "",
    ),
    1: (
        "Er01 — Thermostat de sécurité",
        "Le thermostat de sécurité thermique (Klixon) a déclenché. Surchauffe interne détectée.",
        "Laissez le poêle refroidir. Vérifiez que les grilles de ventilation ne sont pas obstruées et que le brasier est propre.",
    ),
    2: (
        "Er02 — Pressostat / Tirage",
        "Le pressostat de sécurité a détecté un défaut de tirage ou de dépression.",
        "Vérifiez que la porte du poêle est bien fermée, que le conduit de fumée n'est pas obstrué et que l'extracteur tourne normalement.",
    ),
    3: (
        "Er03 — Extinction (manque de chaleur / granulés)",
        "Le poêle s'est éteint car la température des fumées est trop basse. Manque de granulés probable.",
        "Vérifiez le niveau du réservoir de granulés et nettoyez le brasier.",
    ),
    4: (
        "Er04 — Défaut sonde de température",
        "La sonde de température ambiante ou eau est défectueuse.",
        "Vérifiez le connecteur de la sonde.",
    ),
    5: (
        "Er05 — Surchauffe des fumées",
        "La température des fumées a dépassé le seuil maximum de sécurité.",
        "Nettoyez l'échangeur et vérifiez que le conduit n'est pas obstrué.",
    ),
    6: (
        "Er06 — Défaut sonde fumées",
        "La sonde de température des fumées est en défaut.",
        "Vérifiez le câblage de la sonde de fumées.",
    ),
    7: (
        "Er07 — Encodeur / Sonde eau",
        "Défaut de signal encodeur ou sonde eau.",
        "Vérifiez les connexions électroniques.",
    ),
    8: (
        "Er08 — Coupure secteur",
        "Une coupure de courant a eu lieu pendant le fonctionnement.",
        "Le poêle redémarre ou se met en sécurité selon sa programmation.",
    ),
    9: (
        "Er09 — Basse pression / Vis sans fin",
        "Pression d'eau insuffisante ou blocage vis sans fin.",
        "Vérifiez la pression (poêle hydro) ou l'alimentation en granulés.",
    ),
    12: (
        "Er12 — Échec d'allumage",
        "La flamme n'a pas pris dans le délai imparti lors de la phase d'allumage.",
        "Vérifiez que le brasier est propre, que les granulés tombent bien et que la bougie d'allumage fonctionne.",
    ),
    13: (
        "Er13 — Extinction flamme en fonctionnement",
        "La flamme s'est éteinte de façon inattendue en cours de chauffe.",
        "Vérifiez le niveau des granulés et le tirage.",
    ),
    14: (
        "Er14 — Surchauffe carte électronique",
        "La température de la carte mère a dépassé le seuil de sécurité.",
        "Vérifiez la ventilation du boîtier électronique.",
    ),
    15: (
        "Er15 — Coupure secteur en chauffe",
        "Une micro-coupure de courant a été détectée pendant la chauffe.",
        "Vérifiez l'alimentation électrique.",
    ),
}

# Nombre maximal d'entrées conservées dans l'historique des erreurs
MAX_HISTORIQUE_ERREURS = 10
