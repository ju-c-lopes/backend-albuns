import glob
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# Definir caminhos absolutos para a pasta base e pasta de álbuns
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "albuns")

app = FastAPI()

# Configuração do Middleware CORS para permitir requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://ju-c-lopes.github.io/frontend-albuns/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar rota estática para as imagens dos álbuns
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Lista global com os 30 álbuns do acervo organizados por gênero musical
albuns = [
    # Heavy Metal / Thrash Metal
    {"id": 1, "nome": "Metallica - Master Of Puppets", "categoria": "Heavy Metal", "imagem_url": "/albuns/1/imagem"},
    {"id": 2, "nome": "The Beatles - Abbey Road", "categoria": "Rock / Pop", "imagem_url": "/albuns/2/imagem"},
    {"id": 3, "nome": "Judas Priest - Painkiller", "categoria": "Heavy Metal", "imagem_url": "/albuns/3/imagem"},
    {"id": 4, "nome": "Iron Maiden - The Best Of The Beast", "categoria": "Heavy Metal", "imagem_url": "/albuns/4/imagem"},
    {"id": 5, "nome": "Black Sabbath - Sabotage", "categoria": "Heavy Metal / Hard Rock", "imagem_url": "/albuns/5/imagem"},

    {"id": 6, "nome": "Metallica - Metallica", "categoria": "Heavy Metal", "imagem_url": "/albuns/6/imagem"},
    {"id": 7, "nome": "The Offspring - Ixnai On The Hombre", "categoria": "Punk Rock", "imagem_url": "/albuns/7/imagem"},
    {"id": 8, "nome": "Pink Floyd - The Dark Side of the Moon", "categoria": "Progressive Rock", "imagem_url": "/albuns/8/imagem"},
    {"id": 9, "nome": "Pink Floyd - The Division Bell", "categoria": "Progressive Rock", "imagem_url": "/albuns/9/imagem"},
    {"id": 10, "nome": "Led Zeppelin - IV", "categoria": "Hard Rock / Classic Rock", "imagem_url": "/albuns/10/imagem"},

    # Symphonic Metal, Hard Rock & Rock Nacional
    {"id": 11, "nome": "Nightwish - Angel Fall First", "categoria": "Symphonic Metal", "imagem_url": "/albuns/11/imagem"},
    {"id": 12, "nome": "Bon Jovi - Keep The Faith", "categoria": "Hard Rock", "imagem_url": "/albuns/12/imagem"},
    {"id": 13, "nome": "Raul Seixas - Gitã", "categoria": "Rock Nacional / MPB", "imagem_url": "/albuns/13/imagem"},
    {"id": 14, "nome": "Engenheiros do Hawaí - Simples de Coração", "categoria": "Rock Nacional", "imagem_url": "/albuns/14/imagem"},
    {"id": 15, "nome": "Legião Urbana - V", "categoria": "Rock Nacional", "imagem_url": "/albuns/15/imagem"},

    {"id": 16, "nome": "Led Zeppelin - III", "categoria": "Hard Rock / Folk Rock", "imagem_url": "/albuns/16/imagem"},
    {"id": 17, "nome": "Queen - Greatest Hits II", "categoria": "Classic Rock / Pop", "imagem_url": "/albuns/17/imagem"},
    {"id": 18, "nome": "Metallica - Load", "categoria": "Heavy Metal / Hard Rock", "imagem_url": "/albuns/18/imagem"},
    {"id": 19, "nome": "Metallica - Reload", "categoria": "Heavy Metal / Hard Rock", "imagem_url": "/albuns/19/imagem"},
    {"id": 20, "nome": "Pink Floyd - The Wall", "categoria": "Progressive Rock", "imagem_url": "/albuns/20/imagem"},

    # Symphonic, Gothic & Pop
    {"id": 21, "nome": "Nightwish - Imaginaerum", "categoria": "Symphonic Metal", "imagem_url": "/albuns/21/imagem"},
    {"id": 22, "nome": "Within Temptation - Mother Earth", "categoria": "Symphonic Metal", "imagem_url": "/albuns/22/imagem"},
    {"id": 23, "nome": "The Beatles - Magical Mystery Tour", "categoria": "Psychedelic Rock", "imagem_url": "/albuns/23/imagem"},
    {"id": 24, "nome": "Cyndi Lauper - Twelve Deadly Cyns... And Then Some", "categoria": "Pop / New Wave", "imagem_url": "/albuns/24/imagem"},
    {"id": 25, "nome": "Within Temptation - Resist", "categoria": "Symphonic Metal", "imagem_url": "/albuns/25/imagem"},

    {"id": 26, "nome": "Evanescence - Fallen", "categoria": "Alternative Metal / Gothic Rock", "imagem_url": "/albuns/26/imagem"},
    {"id": 27, "nome": "Def Leppard - Adrenalize", "categoria": "Hard Rock / Glam Metal", "imagem_url": "/albuns/27/imagem"},
    {"id": 28, "nome": "Bon Jovi - These Days", "categoria": "Hard Rock", "imagem_url": "/albuns/28/imagem"},
    {"id": 29, "nome": "Nightwish - Wishmaster", "categoria": "Symphonic Metal", "imagem_url": "/albuns/29/imagem"},
    {"id": 30, "nome": "The Cure - Greatest Hits", "categoria": "Post-Punk / Gothic Rock", "imagem_url": "/albuns/30/imagem"},
]

# Endpoint GET /albuns para retornar a lista completa
@app.get("/albuns")
def get_albuns():
    return albuns

# Alias de compatibilidade GET /figurinhas
@app.get("/figurinhas")
def get_figurinhas_alias():
    return albuns

# Endpoint GET /albuns/{id}/imagem para entregar a capa do álbum correspondente
@app.get("/albuns/{id}/imagem")
def get_imagem_album(id: int):
    pattern = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    encontrados = glob.glob(pattern)
    if not encontrados:
        raise HTTPException(status_code=404, detail="Imagem do álbum não encontrada")
    return FileResponse(encontrados[0])

# Alias de compatibilidade GET /figurinhas/{id}/imagem
@app.get("/figurinhas/{id}/imagem")
def get_imagem_figurinha_alias(id: int):
    return get_imagem_album(id)
