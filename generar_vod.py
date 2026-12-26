import json
from pathlib import Path

def generar_m3u(nombre, categoria):
    datos = json.loads(
        Path("catalogo.json").read_text(encoding="utf-8")
    )

    with open(nombre, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")

        for item in datos.get(categoria, []):
            titulo = item.get("titulo", "Sin título")
            url = item.get("url", "")
            grupo = item.get("categoria", categoria)
            imagen = item.get("imagen", "")

            if not url.startswith(("https://", "http://")):
                continue

            f.write(
                f'#EXTINF:-1 tvg-logo="{imagen}" '
                f'group-title="{grupo}",{titulo}\n'
            )
            f.write(url + "\n")

    print(f"Creado: {nombre}")

generar_m3u("PELICULAS.m3u", "peliculas")
generar_m3u("SERIES.m3u", "series")
