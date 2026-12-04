"""Constantes de l'intégration Micro Onduleur Hypontech."""

from datetime import timedelta
from logging import Logger, getLogger

DOMAIN = "micro_onduleur_hypontech"
LOGGER: Logger = getLogger(__package__)

CONF_PLANT_ID = "plant_id"
CONF_LAYOUT_ID = "layout_id"

BASE_URL = "https://api.hypon.cloud/v2"
# Durée de vie supposée du jeton : on se reconnecte de toute façon dès que l'API répond 401
TOKEN_VALIDITY = 3600
REQUEST_TIMEOUT = 15

# Rythme des mises à jour
INTERVAL_DAY = timedelta(seconds=60)
INTERVAL_NIGHT = timedelta(minutes=30)
# Production mois / année : endpoints plus lents, une fois par heure suffit
INTERVAL_SLOW = timedelta(hours=1)
# Jour / nuit : du lever du soleil − 30 min au coucher + 45 min (position de Home Assistant)
SUN_MARGIN_BEFORE = timedelta(minutes=30)
SUN_MARGIN_AFTER = timedelta(minutes=45)
# Secours si le lever / coucher n'est pas calculable : heures locales fixes
SOLAR_HOUR_START = 6
SOLAR_HOUR_END = 22
STORAGE_VERSION = 1
# Au-delà de cette durée sans réponse du cloud, les capteurs passent « indisponible »
# (avant, ils gardent leur dernière valeur connue)
MAX_STALE = timedelta(minutes=15)
