# ara1986 · Cookbook Collection Organizer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Conoce tu estantería: ocupación, favoritos y cuánto cocinas realmente de ella.**

## Qué hace

Organiza una colección de recetarios desde cinco números — libros, favoritos, recetas cocinadas este año, capacidad y lista de deseos — en ocupación, espacios libres, proporción de favoritos, usos por libro, días entre recetas y años para rotar toda la estantería, avisando de estanterías llenas, listas que no caben y libros que solo juntan polvo.

## Demo (determinista, sin conexión)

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

![Captura](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1986 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1986 serve        # http://127.0.0.1:19860
./bin/ara1986 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1986","porta":19860}` |
| `GET /api/demo` | resultado de la demo determinista |
| `POST /api/shelf` | cálculo principal, cuerpo JSON como `exemplo/shelf.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: solo escucha en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Conteos, no un catálogo: no guarda títulos, autores ni dónde está cada libro. La rotación supone un ritmo uniforme todo el año; una maratón de pasteles en diciembre rompe el promedio. Dona sin culpa — la estantería es para cocinar.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
