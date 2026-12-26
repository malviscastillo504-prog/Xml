import json
from pathlib import Path

def generar_m3u(nombre, categoria):
    archivo = Path(nombre)
    archivo.write_text("#EXTM3U\n", encoding="utf-8")

    catalogo = Path("catalogo.json")

    if not catalogo.exists():
        print("No existe catalogo.json")
        return

    datos = json.loads(catalogo.read_text(encoding="utf-8"))

    with archivo.open("a", encoding="utf-8") as f:
        for item in datos.get(categoria, []):
            titulo = item.get("titulo", "Sin título")
            enlace = item.get("url", "")
            grupo = item.get("categoria", categoria)

            if enlace.startswith(("https://", "http://")):
                f.write(
                    f'#EXTINF:-1 group-title="{grupo}",{titulo}\n'
                    f'{enlace}\n'
                )

    print(f"Lista creada: {nombre}")

generar_m3u("PELICULAS.m3u", "peliculas")
generar_m3u("SERIES.m3u", "series")
