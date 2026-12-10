
from playwright.sync_api import sync_playwright
import json
import time

URL = "https://deporflix.co/canales/espn/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    page = browser.new_page()

    try:
        page.goto(
            URL,
            wait_until="domcontentloaded",
            timeout=60000
        )

        page.wait_for_timeout(10000)

        resultado = {
            "pagina": URL,
            "titulo": page.title(),
            "url_final": page.url,
            "opciones_detectadas": []
        }

        # Inspeccionar los elementos visibles de la página
        elementos = page.locator(
            "button, iframe, a, video"
        )

        for i in range(elementos.count()):
            elemento = elementos.nth(i)

            try:
                if elemento.is_visible():
                    resultado["opciones_detectadas"].append({
                        "tipo": elemento.evaluate(
                            "(el) => el.tagName"
                        ),
                        "texto": elemento.inner_text(
                            timeout=2000
                        ) if elemento.evaluate(
                            "(el) => el.tagName !== 'VIDEO' && el.tagName !== 'IFRAME'"
                        ) else ""
                    })
            except Exception:
                continue

        with open(
            "resultado.json",
            "w",
            encoding="utf-8"
        ) as archivo:
            json.dump(
                resultado,
                archivo,
                ensure_ascii=False,
                indent=4
            )

    except Exception as error:
        print("Error:", error)

    finally:
        browser.close()
