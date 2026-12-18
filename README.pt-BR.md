# ara1986 · Cookbook Collection Organizer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Conheça sua estante: ocupação, favoritos e quantas vezes você realmente cozinha dela.**

## O que faz

Organiza uma coleção de livros de receita a partir de cinco números — livros, favoritos, receitas cozinhadas este ano, capacidade da estante e lista de desejos — em ocupação, espaços livres, parcela de favoritos, usos por livro, dias entre receitas e anos para rodar a estante toda, alertando para estante lotada, lista que não cabe e livros que só juntam pó.

## Demo (determinística, offline)

```bash
./bin/ara1986 demo
./bin/ara1986 shelf exemplo/shelf.json
```

```json
{
  "books": 48,
  "shelf_fill_pct": 80.0,
  "free_slots": 12,
  "favorite_share_pct": 25.0,
  "cooks_per_book": 0.75,
  "days_between_cooks": 10.1,
  "years_full_rotation": 1.3,
  "warnings": []
}
```

![Print](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1986 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1986 serve        # http://127.0.0.1:19860
./bin/ara1986 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1986","porta":19860}` |
| `GET /api/demo` | resultado da demo determinística |
| `POST /api/shelf` | cálculo principal, corpo JSON como `exemplo/shelf.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: só escuta em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Contagens, não um catálogo: não guarda títulos, autores nem onde cada livro está. A rotação supõe ritmo uniforme o ano todo; uma maratona de bolos em dezembro quebra a média. Doe sem culpa — a estante é para cozinhar.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
