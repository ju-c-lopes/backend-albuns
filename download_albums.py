import os
import re
import time
import requests
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(PASTA_BASE, ".env")
load_dotenv(env_path)

DISCOGS_TOKEN = os.getenv("DISCOGS_TOKEN")
PASTA_IMAGENS = os.path.join(PASTA_BASE, "albuns")
ARQUIVO_ALBUMS = os.path.join(os.path.dirname(PASTA_BASE), "albums.txt")

# Garante que a pasta de imagens exista
os.makedirs(PASTA_IMAGENS, exist_ok=True)

def baixar_capas_albuns():
    if not DISCOGS_TOKEN or DISCOGS_TOKEN == "SEU_DISCOGS_TOKEN_AQUI":
        print("⚠️  ATENÇÃO: Insira seu token da API Discogs no arquivo backend/.env para continuar!")
        return

    if not os.path.exists(ARQUIVO_ALBUMS):
        print(f"❌ Arquivo de álbuns não encontrado em: {ARQUIVO_ALBUMS}")
        return

    headers = {
        "User-Agent": "AlbumStickerApp/1.0",
        "Authorization": f"Discogs token={DISCOGS_TOKEN}"
    }

    with open(ARQUIVO_ALBUMS, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f if linha.strip()]

    print(f"🎵 Processando {len(linhas)} álbuns do arquivo albums.txt...\n")

    for linha in linhas:
        # Exemplo de formato: "01-Metallica - Master Of Puppets"
        match = re.match(r"^(\d+)-(.*)$", linha)
        if not match:
            print(f"⚠️  Linha em formato inesperado ignorada: {linha}")
            continue

        item_id = int(match.group(1))
        termo_busca = match.group(2).strip()

        print(f"🔎 [#{item_id:02d}] Buscando: {termo_busca}...")

        url_api = "https://api.discogs.com/database/search"
        params = {
            "q": termo_busca,
            "type": "release"
        }

        try:
            resposta = requests.get(url_api, headers=headers, params=params, timeout=10)
            
            if resposta.status_code != 200:
                print(f"   ❌ Erro na API (Status {resposta.status_code}): {resposta.text}")
                continue

            dados = resposta.json()
            resultados = dados.get("results", [])

            if not resultados:
                print(f"   ⚠️  Nenhum resultado encontrado para '{termo_busca}'")
                continue

            # Obtém a URL da imagem de capa do primeiro resultado
            primeiro_resultado = resultados[0]
            cover_url = primeiro_resultado.get("cover_image") or primeiro_resultado.get("thumb")

            if not cover_url:
                print(f"   ⚠️  Nenhuma imagem disponível para '{termo_busca}'")
                continue

            # Baixa a imagem da capa
            img_res = requests.get(cover_url, headers=headers, timeout=15)
            if img_res.status_code == 200:
                extensao = ".jpg"
                if "png" in cover_url.lower():
                    extensao = ".png"
                elif "webp" in cover_url.lower():
                    extensao = ".webp"

                nome_arquivo = f"{item_id:02d}-{termo_busca}{extensao}"
                nome_arquivo_limpo = re.sub(r'[\\/*?:"<>|]', "", nome_arquivo)
                caminho_final = os.path.join(PASTA_IMAGENS, nome_arquivo_limpo)

                with open(caminho_final, "wb") as f_img:
                    f_img.write(img_res.content)

                print(f"   ✅ Salvo em: {nome_arquivo_limpo}")
            else:
                print(f"   ❌ Falha ao baixar imagem (Status {img_res.status_code})")

        except Exception as e:
            print(f"   ❌ Exceção ao processar: {e}")

        # Pequena pausa para respeitar o Rate Limit da API do Discogs
        time.sleep(1)

    print("\n🎉 Processamento concluído!")

if __name__ == "__main__":
    baixar_capas_albuns()
