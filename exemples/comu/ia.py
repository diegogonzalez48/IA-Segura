"""Client mínim d'Ollama, només amb la biblioteca estàndard de Python.

Mesures de seguretat:
- només parla amb aquest mateix equip (127.0.0.1, ::1 o localhost);
- no fa servir cap servidor intermediari ni segueix redireccions: les dades no poden sortir per error;
- rebutja els models «cloud», que no s'executen a l'equip;
- neteja els caràcters de control abans d'escriure res a la terminal.
"""
import json
import os
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

URL = os.environ.get("IA_URL", "http://127.0.0.1:11434")
MODEL = os.environ.get("IA_MODEL", "granite4.2:3b")


class ErrorIA(Exception):
    """Error que s'explica a l'usuari sense traça."""


class _SenseRedireccions(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_obre = urllib.request.build_opener(urllib.request.ProxyHandler({}), _SenseRedireccions).open


def _comprova(url, model):
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "http" or parts.hostname not in ("127.0.0.1", "::1", "localhost"):
        raise ErrorIA(f"Només es permet un servidor d'aquest equip, no {url}")
    if "cloud" in model.rpartition(":")[2]:
        raise ErrorIA(f"{model} s'executa al núvol: no el fem servir")


def net(text):
    """Treu els caràcters de control i els invisibles; conserva salts de línia i tabuladors."""
    return "".join(c for c in str(text) if c in "\n\t" or unicodedata.category(c) not in ("Cc", "Cf"))


def xat(missatges, model=MODEL, esquema=None, temperatura=0.0, llavor=42, context=4096, maxim=700, temps=600):
    """Envia una conversa i torna {text, entrada, sortida, segons, tallada}."""
    _comprova(URL, model)
    cos = {
        "model": model,
        "messages": missatges,
        "stream": False,
        "think": False,
        "options": {"temperature": temperatura, "seed": llavor, "num_ctx": context, "num_predict": maxim},
    }
    if esquema:
        cos["format"] = esquema
    peticio = urllib.request.Request(
        URL + "/api/chat", json.dumps(cos).encode(), {"Content-Type": "application/json"}
    )
    try:
        with _obre(peticio, timeout=temps) as resposta:
            dades = json.load(resposta)
    except urllib.error.HTTPError as error:
        raise ErrorIA(f"El servidor respon {error.code}: {net(error.read(300).decode(errors='replace'))}") from None
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        raise ErrorIA(f"No puc parlar amb {URL}: {error}") from None
    entrada = dades.get("prompt_eval_count", 0)
    if entrada >= context - 1:
        raise ErrorIA("El text no cap al context: el model no l'ha llegit sencer")
    return {
        "text": dades["message"]["content"],
        "entrada": entrada,
        "sortida": dades.get("eval_count", 0),
        "segons": round(dades.get("total_duration", 0) / 1e9, 1),
        "tallada": dades.get("done_reason") == "length",
    }
