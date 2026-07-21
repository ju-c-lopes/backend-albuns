# Music Albums

Aplicação web com frontend separado e backend em Python para exibir álbuns/figurinhas em um álbum interativo.

O projeto funciona assim:

- o backend, em FastAPI com Uvicorn, serve os dados dos álbuns e as imagens locais;
- o frontend consome a API do backend e renderiza as capas dos álbuns nas posições corretas;
- existe também um script para baixar capas pela API do Discogs usando um token guardado em `backend/.env`.

## Funcionalidades

- Lista 30 álbuns organizados por ID.
- Serve imagens dos álbuns pelo backend.
- Renderiza o álbum no frontend com navegação entre páginas.
- Baixa capas da Discogs para a pasta local de imagens.
- Mantém o token da Discogs fora do Git por meio do `.gitignore`.

## Estrutura do projeto

```text
.
├── backend/
│   ├── albums.txt
│   ├── main.py
│   ├── download_albums.py
│   ├── albuns/
│   └── .env
└── frontend/
    ├── index.html
    ├── app.js
    └── style.css
```

## Pré-requisitos

- Python 3.10+ recomendado
- `pip`
- Navegador moderno

## Instalação

### 1. Criar e ativar um ambiente virtual

```bash
cd "/home/user/Documents/nome-projeto/backend"
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar o token da Discogs, se for usar o downloader

Crie o arquivo `backend/.env` com o conteúdo abaixo trocando `seu_token_aqui` pelo token obtido na Discogs:

```env
DISCOGS_TOKEN=seu_token_aqui
```

## Como executar

### Backend

Dentro da pasta `backend`:

```bash
uvicorn main:app --reload
```

O servidor sobe, por padrão, em `http://localhost:8000`.

### Frontend

Abra a pasta `frontend` no navegador ou sirva os arquivos estáticos com sua forma preferida de desenvolvimento.

O frontend consome a API em `http://localhost:8000/albuns` e carrega as imagens usando os caminhos retornados pelo backend.

## Baixar capas do Discogs

O script `backend/download_albums.py` lê o arquivo `albums.txt`, procura os álbuns na API do Discogs e salva as imagens na pasta `backend/albuns/`.

Execute com o ambiente virtual ativo:

```bash
cd "/home/user/Documents/nome-projeto/backend"
python download_albums.py
```

Se o token não estiver configurado em `backend/.env`, o script avisa e não continua.

## Endpoints da API

### `GET /albuns`

Retorna a lista de álbuns com `id`, `nome`, `categoria` e `imagem_url`.

### `GET /figurinhas`

Alias de compatibilidade para retornar a mesma lista de álbuns.

### `GET /albuns/{id}/imagem`

Retorna a imagem local do álbum correspondente.

### `GET /figurinhas/{id}/imagem`

Alias de compatibilidade para o endpoint de imagem.

## Observações

- O backend usa CORS liberado para facilitar o consumo pelo frontend.
- O diretório `backend/albuns/` precisa conter as imagens no formato esperado para que o álbum seja renderizado corretamente.
- O arquivo `.env` deve permanecer fora do Git.

## Licença

Projeto pessoal para fins educacionais.
