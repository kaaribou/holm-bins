"""API de la carte : lecture des poubelles et réglages, aperçu des dates, enregistrement (administrateurs), sortie."""
from __future__ import annotations

import asyncio
import logging
import os
from datetime import timedelta

from aiohttp import web

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.components.http import HomeAssistantView
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant, callback

from .const import DOMAIN, SNAPSHOT, SNAPSHOT_OLD, SNAPSHOT_URL, SOURCES, STYLES

_LOGGER = logging.getLogger(__name__)


def _entry(hass: HomeAssistant):
    entries = [e for e in hass.config_entries.async_entries(DOMAIN) if e.state is ConfigEntryState.LOADED and getattr(e, "runtime_data", None)]
    return entries[0] if entries else None


async def _wait_entry(hass: HomeAssistant, timeout: float = 15.0):
    """L'entrée chargée ; si elle est en train de se recharger (après un enregistrement), on attend qu'elle revienne."""
    for _ in range(int(timeout * 4)):
        if entry := _entry(hass):
            return entry
        if not hass.config_entries.async_entries(DOMAIN):
            return None
        await asyncio.sleep(0.25)
    return None


def _structure(bins: list[dict]) -> list[tuple]:
    """Ce qui impose de recharger l'intégration : poubelles ajoutées, supprimées ou renommées (entités et appareils)."""
    return [(b.get("id"), b.get("name")) for b in bins]


@callback
def async_register(hass: HomeAssistant) -> None:
    for cmd in (ws_get, ws_save, ws_preview, ws_out, ws_test, ws_check):
        websocket_api.async_register_command(hass, cmd)
    hass.http.register_view(SnapshotView())
    hass.async_add_executor_job(_remove_old_snapshot, hass.config.path(SNAPSHOT_OLD))


class SnapshotView(HomeAssistantView):
    """Photo de la dernière vérification caméra, réservée aux utilisateurs connectés (ou à une adresse signée)."""

    url = SNAPSHOT_URL
    name = "api:holm_bins:snapshot"
    requires_auth = True

    async def get(self, request: web.Request) -> web.StreamResponse:
        hass = request.app["hass"]
        path = hass.config.path(SNAPSHOT)
        if not await hass.async_add_executor_job(os.path.isfile, path):
            return web.Response(status=404)
        return web.FileResponse(path, headers={"Cache-Control": "no-store"})


def _remove_old_snapshot(path: str) -> None:
    """Jusqu'à la 1.4.0, la photo était dans « www » : lisible par tous sans connexion (#10). On l'efface."""
    try:
        if os.path.isfile(path):
            os.remove(path)
            _LOGGER.info("Ancienne photo de vérification supprimée de www : %s", path)
        folder = os.path.dirname(path)
        if os.path.isdir(folder) and not os.listdir(folder):
            os.rmdir(folder)
    except OSError as err:
        _LOGGER.warning("Impossible de supprimer l'ancienne photo %s : %s", path, err)


def _check_out(hass, check: dict) -> dict:
    """Dernière vérification pour la carte : adresse de la photo signée (1 h) pour l'utilisateur connecté."""
    if not check or not check.get("time"):
        return check
    from homeassistant.components.http.auth import async_sign_path  # noqa: PLC0415

    return {**check, "image": async_sign_path(hass, SNAPSHOT_URL, timedelta(hours=1))}


def _not_loaded(connection, msg):
    # le code « not_loaded » est traduit par la carte ; le message reste en anglais pour les autres clients
    connection.send_error(msg["id"], "not_loaded", "HOLM Bins is not set up")


@websocket_api.websocket_command({vol.Required("type"): "holm_bins/get"})
@callback
def ws_get(hass, connection, msg):
    entry = _entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    m = entry.runtime_data
    notify = sorted(hass.services.async_services().get("notify", {}).keys())
    connection.send_result(msg["id"], {
        "bins": m.bins, "settings": m.settings, "admin": connection.user.is_admin,
        "notify_services": [s for s in notify if s not in ("send_message", "persistent_notification")],
        "styles": list(STYLES), "sources": list(SOURCES), "last_check": _check_out(hass, m.last_check),
    })


_BIN = vol.Schema({vol.Optional("id"): str, vol.Required("name"): str}, extra=vol.ALLOW_EXTRA)


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "holm_bins/save", vol.Required("bins"): [_BIN], vol.Optional("settings"): dict})
@websocket_api.async_response
async def ws_save(hass, connection, msg):
    entry = await _wait_entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    m = entry.runtime_data
    before = _structure(m.bins)
    await m.async_replace(msg["bins"], msg.get("settings"))
    if _structure(m.bins) != before:
        # poubelles ajoutées, supprimées ou renommées : rechargement complet (entités, appareils), terminé avant de répondre
        await hass.config_entries.async_reload(entry.entry_id)
        entry = _entry(hass)
        m = entry.runtime_data if entry else m
        reloaded = True
    else:
        # simples réglages (dates, couleurs, notifications…) : appliqués sur place, sans recharger
        await m.async_apply()
        reloaded = False
    connection.send_result(msg["id"], {"ok": True, "bins": m.bins, "reloaded": reloaded})


@websocket_api.websocket_command({vol.Required("type"): "holm_bins/preview", vol.Required("bin"): dict, vol.Optional("count", default=6): int})
@websocket_api.async_response
async def ws_preview(hass, connection, msg):
    entry = await _wait_entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    m = entry.runtime_data
    dates = await m.async_preview(msg["bin"], min(24, msg["count"]))
    cal = msg["bin"].get("calendar")
    connection.send_result(msg["id"], {"dates": dates, "names": m.calendar_names(cal) if cal else []})


@websocket_api.websocket_command({vol.Required("type"): "holm_bins/out", vol.Required("bin"): str, vol.Required("out"): bool})
@callback
def ws_out(hass, connection, msg):
    entry = _entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    entry.runtime_data.set_out(msg["bin"], msg["out"])
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "holm_bins/test"})
@websocket_api.async_response
async def ws_test(hass, connection, msg):
    entry = await _wait_entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    connection.send_result(msg["id"], {"sent": await entry.runtime_data.async_test_notification()})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "holm_bins/check"})
@websocket_api.async_response
async def ws_check(hass, connection, msg):
    """Vérification par caméra à la demande (test : ne marque rien comme sorti et n'envoie pas d'alerte)."""
    entry = await _wait_entry(hass)
    if not entry:
        return _not_loaded(connection, msg)
    connection.send_result(msg["id"], _check_out(hass, await entry.runtime_data.async_camera_check(force=True)))
