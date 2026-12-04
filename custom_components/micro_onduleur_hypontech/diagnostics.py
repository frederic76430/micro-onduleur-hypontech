"""Diagnostics (Paramètres → Appareils & services → ⋮ → Télécharger les diagnostics)."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant

from .coordinator import HypontechConfigEntry

# Identifiants masqués : le fichier peut être joint sans risque à une issue GitHub
A_MASQUER = {CONF_USERNAME, CONF_PASSWORD}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: HypontechConfigEntry
) -> dict[str, Any]:
    """Données utiles au dépannage, sans e-mail ni mot de passe."""
    coordinator = entry.runtime_data
    return {
        "entry": {
            "title": entry.title,
            "version": f"{entry.version}.{entry.minor_version}",
            "data": async_redact_data(dict(entry.data), A_MASQUER),
        },
        "coordinator": {
            "last_update_success": coordinator.last_update_success,
            "update_interval": str(coordinator.update_interval),
            "derniere_reponse": coordinator.derniere_reponse,
            "valeurs_veille_ignorees": dict(coordinator.veille),
        },
        "data": dict(coordinator.data or {}),
    }
