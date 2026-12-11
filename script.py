from pathlib import Path
import json
from datetime import datetime, timezone

PAGINA = "https://deporflix.co/canales/espn/"

# Las tres fuentes que indicaste como disponibles.
# Se deben proporcionar mediante un mecanismo autorizado
# de actualización de URL del proveedor.

ARCHIVO = "al.dat"

def generar_lista(fuentes):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")

        for nombre, url in fuentes.items():
            if not url:
                continue

            f.write(
                f'#EXTINF:-1 tvg-name="{nombre}" '
                f'group-title="Deportes",{nombre}\n'
            )
            f.write(url + "\n")

    print("Lista M3U generada correctamente.")

def main():
    print("Página ESPN:", PAGINA)
    print("Actualización:", datetime.now(timezone.utc))

    # Aquí se conectará el mecanismo autorizado
    # que proporciona las URL vigentes.
    fuentes = {}

    generar_lista(fuentes)

if __name__ == "__main__":
    main()
