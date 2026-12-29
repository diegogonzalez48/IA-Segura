#!/usr/bin/env python3
"""Mira què ofereix un servidor MCP oficial, sense cap IA pel mig.

Només parla amb Microsoft Learn: documentació pública, sense compte ni clau.
Ús: python3 mira_servidor.py ["text a cercar"]
"""
import json
import sys
import urllib.request

URL = "https://learn.microsoft.com/api/mcp"
VERSIO = "2025-06-18"


def llegeix(cos: str) -> dict:
    """La resposta pot venir com a JSON o com a esdeveniments «data: …»."""
    if cos.lstrip().startswith("{"):
        return json.loads(cos)
    for linia in cos.splitlines():
        if linia.startswith("data:") and '"jsonrpc"' in linia:
            dades = json.loads(linia[5:])
            if "result" in dades or "error" in dades:
                return dades
    raise ValueError("resposta que no s'entén: " + cos[:200])


def demana(metode: str, parametres: dict, sessio: str | None = None) -> tuple[dict, str | None]:
    cos = {"jsonrpc": "2.0", "id": 1, "method": metode, "params": parametres}
    capcaleres = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": VERSIO,
        "User-Agent": "IA-Segura (material docent)",
    }
    if sessio:
        capcaleres["Mcp-Session-Id"] = sessio
    peticio = urllib.request.Request(URL, json.dumps(cos).encode(), capcaleres)
    with urllib.request.urlopen(peticio, timeout=60) as r:
        resposta, sessio = llegeix(r.read().decode()), r.headers.get("Mcp-Session-Id") or sessio
    if "error" in resposta:
        raise SystemExit(f"El servidor ha respost amb un error: {resposta['error']}")
    return resposta["result"], sessio


def main() -> int:
    cerca = sys.argv[1] if len(sys.argv) > 1 else "Get-ADUser disabled accounts"
    inici = {"protocolVersion": VERSIO, "capabilities": {}, "clientInfo": {"name": "ia-segura", "version": "1"}}
    _, sessio = demana("initialize", inici)
    eines, sessio = demana("tools/list", {}, sessio)
    print("Eines que ofereix el servidor:")
    for eina in eines["tools"]:
        print(f"\n- {eina['name']}\n  {' '.join(eina.get('description', '').split())[:300]}")
    resultat, _ = demana("tools/call", {"name": "microsoft_docs_search", "arguments": {"query": cerca}}, sessio)
    text = "\n".join(c.get("text", "") for c in resultat["content"])
    print(f"\nCerca: {cerca}\n{text[:900]}")
    return 0 if eines["tools"] and text else 1


if __name__ == "__main__":
    sys.exit(main())
