import re
from playwright.sync_api import sync_playwright

# Pon aquí los canales con su URL exacta (/canales/nombre-del-canal/)
CANALES = {
    "ESPN": "https://deporflix.co/canales/espn/",
    # Para agregar más canales, copia la URL de cada uno desde Chrome y ponla aquí abajo:
    # "ESPN 2": "https://deporflix.co",
    # "DSports": "https://deporflix.co",
}

with sync_playwright() as p:
  browser = p.chromium.launch(headless=True)
  context = browser.new_context(
      user_agent=(
          "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
          " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
      )
  )

  with open("al.dat", "w", encoding="utf-8") as archivo:
    archivo.write("#EXTM3U\n")

    for nombre, url_canal in CANALES.items():
      enlace_capturado = None
      referer_capturado = url_canal

      page = context.new_page()

      # Escucha todas las peticiones de red del reproductor hasta atrapar el .m3u8 con token
      def interceptar_peticion(request):
        nonlocal enlace_capturado, referer_capturado
        if ".m3u8" in request.url and not enlace_capturado:
          enlace_capturado = request.url
          referer_capturado = request.headers.get("referer", url_canal)

      page.on("request", interceptar_peticion)

      try:
        page.goto(url_canal, wait_until="domcontentloaded", timeout=25000)
        # Espera unos segundos a que cargue la OPCIÓN 1 y el reproductor pida el video
        page.wait_for_timeout(8000)

        if enlace_capturado:
          archivo.write(f"#EXTINF:-1, {nombre}\n")
          archivo.write(f"#EXTVLCOPT:http-referrer={referer_capturado}\n")
          archivo.write(enlace_capturado + "\n")
      except Exception:
        pass
      finally:
        page.close()

  browser.close()
