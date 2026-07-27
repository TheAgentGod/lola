# -*- coding: utf-8 -*-
"""
lola · API de datos
-------------------
Un servicio que Lovable llama para pedir los datos de un artista.
Lovable NUNCA habla con Spotify; habla con lola, y lola scrapea.

Endpoints:
    GET /            -> comprueba que está viva
    GET /artista/{id} -> datos reales del artista (oyentes, ciudades, relacionados)
    GET /techy        -> atajo: los datos de Techy Fatule (nuestro test)

Se despliega en Render como Web Service. Arranca solo.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests
import json

app = FastAPI(title="lola", description="Motor de datos de artistas")

# Deja que Lovable (desde el navegador) pueda llamar a esta API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # en producción: pon aquí tu dominio de Lovable
    allow_methods=["GET"],
    allow_headers=["*"],
)

TECHY_ID = "6qpTu1AzEuiBommRAqk3Xe"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/122.0 Safari/537.36")
HEADERS = {"User-Agent": UA, "Accept-Language": "es-ES,es;q=0.9", "App-Platform": "WebPlayer"}
OVERVIEW_SHA = "4bc52527bb77a5f8bbb9afe491e9aa725698d29ab73bff58d49169ee29800167"


def get_token():
    url = ("https://open.spotify.com/get_access_token"
           "?reason=transport&productType=web_player")
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return r.json()["accessToken"]


def artist_overview(artist_id):
    token = get_token()
    url = "https://api-partner.spotify.com/pathfinder/v1/query"
    params = {
        "operationName": "queryArtistOverview",
        "variables": json.dumps({"uri": f"spotify:artist:{artist_id}", "locale": ""}),
        "extensions": json.dumps({"persistedQuery": {"version": 1, "sha256Hash": OVERVIEW_SHA}}),
    }
    h = {**HEADERS, "Authorization": "Bearer " + token}
    r = requests.get(url, headers=h, params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def parse(overview):
    a = overview["data"]["artistUnion"]
    prof = a.get("profile", {})
    stats = a.get("stats", {})
    ciudades = [{
        "ciudad": c.get("city"),
        "pais": c.get("country"),
        "oyentes": c.get("numberOfListeners"),
    } for c in stats.get("topCities", {}).get("items", [])]
    rel = a.get("relatedContent", {}).get("relatedArtists", {}).get("items", [])
    relacionados = [r.get("profile", {}).get("name") for r in rel][:10]
    return {
        "nombre": prof.get("name"),
        "verificado": prof.get("verified"),
        "seguidores": stats.get("followers"),
        "oyentes_mensuales": stats.get("monthlyListeners"),
        "top_ciudades": ciudades,
        "artistas_relacionados": relacionados,
    }


@app.get("/")
def viva():
    return {"lola": "viva", "prueba": "/techy"}


@app.get("/artista/{artist_id}")
def artista(artist_id: str):
    try:
        return parse(artist_overview(artist_id))
    except requests.HTTPError as e:
        raise HTTPException(status_code=502,
                            detail=f"Spotify respondió {e.response.status_code}. "
                                   "El hash o el token pueden haber caducado.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/techy")
def techy():
    return artista(TECHY_ID)
