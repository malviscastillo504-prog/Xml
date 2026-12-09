from playwright.sync_api import sync_playwright

BASE = "https://deporflix.co"

CANALES = {
    "ESPN": BASE + "/canales/espn/",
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
      captura = []
      page = context.new_page()

      def interceptar(request):
        if ".m3u8" in request.url and not captura:
          ref = request.headers.get("referer", url_canal)
          captura.append((request.url, ref))

      page.on("request", interceptar)

      try:
        page.goto(url_canal, wait_until="domcontentloaded", timeout=25000)
        page.wait_for_timeout(8000)

        if captura:
          enlace_final, referer_final = captura[0]
          archivo.write(f"#EXTINF:-1, {nombre}\n")
          archivo.write(f"#EXTVLCOPT:http-referrer={referer_final}\n")
          archivo.write(enlace_final + "\n")
      except Exception:
        pass
      finally:
        page.close()

  browser.close()

