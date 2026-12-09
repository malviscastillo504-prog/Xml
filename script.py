import re
import requests

# Pon aquí el nombre del canal y la URL específica de ESE canal (no la portada)
CANALES = {
    "ESPN": "https://deporflix.co",
    "ESPN 2": "https://deporflix.co",
    # Añade aquí los demás canales siguiendo el mismo formato
}

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Referer": "https://deporflix.co/",
}


def buscar_m3u8(url, referer):
  try:
    h = headers.copy()
    h["Referer"] = referer
    html = requests.get(url, headers=h, timeout=10).text

    # 1. Busca el enlace .m3u8 directamente en la página
    m3u8 = re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', html)
    if m3u8:
      return m3u8[0], url

    # 2. Si no está ahí, busca los reproductores incrustados (iframes) y entra a revisar adentro
    iframes = re.findall(r'<iframe[^>]+src=["\']([^"\']+)["\']', html, re.I)
    for iframe_url in iframes:
      if iframe_url.startswith("//"):
        iframe_url = "https:" + iframe_url
      if iframe_url.startswith("http"):
        sub_html = requests.get(iframe_url, headers=h, timeout=10).text
        sub_m3u8 = re.findall(
            r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', sub_html
        )
        if sub_m3u8:
          return sub_m3u8[0], iframe_url
  except Exception:
    pass
  return None, None


with open("al.dat", "w", encoding="utf-8") as archivo:
  archivo.write("#EXTM3U\n")
  for nombre, url_canal in CANALES.items():
    enlace_final, origen = buscar_m3u8(url_canal, "https://deporflix.co/")
    if enlace_final:
      archivo.write(f"#EXTINF:-1, {nombre}\n")
      archivo.write(f"#EXTVLCOPT:http-referrer={origen}\n")
      archivo.write(enlace_final + "\n")
