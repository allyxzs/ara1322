# ARA 1322 · Archivo de Fotografía Antigua

[English](README.md) · [Português](README.pt-BR.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1322 logo" width="120">

> Cada negativo merece un registro completo y un hogar fresco y seco.

Preserva registros y metadatos de fotografía antigua, sobre a sobre. Audita registros de catálogo en cuanto a completitud de metadatos y riesgo de preservación por condición y temperatura/humedad de guarda, con notas por registro y próximas acciones concretas.

## Qué hace

- Completitud % sobre 9 campos de metadatos por registro.
- Nota de preservación (0–100) por condición, temperatura y humedad relativa, con bandas de riesgo.
- Lista de acciones por registro (completar metadatos, enfriar la caja, reubicar frágiles…).

## Demo sin conexión (salida real)

```text
ARA 1322 · Old Photography Archive — offline demo (fictional fixed records)
NEG-01 · Harbour at dawn (1897) — completeness 100%, preservation 95/100 (stable)
NEG-02 · Market square (1904) — completeness 89%, preservation 45/100 (at-risk); Rehouse in acid-free sleeve and handle with gloves; Cool storage from 23C towards 18C or below; Dehumidify from 58% RH towards 35-45%; Complete missing metadata: creator
NEG-03 · Studio portrait (1912) — completeness 100%, preservation 8/100 (critical); Rehouse in acid-free sleeve and handle with gloves; Cool storage from 26C towards 18C or below; Dehumidify from 66% RH towards 35-45%
NEG-04 · Railway station (1926) — completeness 100%, preservation 95/100 (stable); Nitrate film: isolate, cold-store and follow local fire rules
Archive: 4 records, avg completeness 97%, avg preservation 61/100; most urgent: NEG-03.
```

## Entrada de ejemplo

`exemplo/registros.json`:

```json
{
  "records": [
    {
      "id": "NEG-01",
      "title": "Harbour at dawn",
      "year": 1897,
      "process": "gelatin silver",
      "creator": "M. Alves",
      "location": "Box A1",
      "condition": "good",
      "storageTempC": 18,
      "storageRhPct": 38
    },
    {
      "id": "NEG-02",
      "title": "Market square",
      "year": 1904,
      "process": "albumen",
      "creator": "",
      "location": "Box A1",
      "condition": "fragile",
      "storageTempC": 23,
      "storageRhPct": 58
    },
    {
      "id": "NEG-03",
      "title": "Studio portrait",
      "year": 1912,
      "process": "gelatin silver",
      "creator": "R. Prado",
      "location": "Box B2",
      "condition": "poor",
      "storageTempC": 26,
      "storageRhPct": 66
    },
    {
      "id": "NEG-04",
      "title": "Railway station",
      "year": 1926,
      "process": "nitrate film",
      "creator": "L. Costa",
      "location": "Vault C",
      "condition": "good",
      "storageTempC": 12,
      "storageRhPct": 35
    }
  ]
}
```

## Cómo ejecutarlo

Requires Python 3.10+. Zero dependencies, standard library only.

```sh
./bin/ara1322 demo
./bin/ara1322 audit exemplo/registros.json
./bin/ara1322 grafico assets/grafico.svg
./bin/ara1322 serve          # http://127.0.0.1:13220/
make check
```

The web UI is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector; the choice is saved in `localStorage`. The CLI accepts `--lang en|pt|es`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1322","porta":13220}`
- `GET /api/demo` → deterministic offline demo as JSON
- `POST /api/audit` → JSON body like the example above

## Captura de la interfaz

![Captura de la interfaz](assets/print.png)

## Gráfico

![Gráfico](assets/grafico.svg)

## Pruebas

```sh
make test
make check   # tests + deterministic chart diff + demo + example
```

Tests cover the core logic, the HTTP API and the trilingual UI/READMEs (same i18n key set in EN/PT/ES, selector, English default, saved preference).

## Privacidad

Local and private: the server binds only to `127.0.0.1:13220`, there is no external network, no CDN, no telemetry and no account. Your input never leaves this machine.

## Límites honestos

Las notas son una heurística local transparente para triaje, no una evaluación de conservación. La película de nitrato y el moho exigen manejo especializado y normas locales de seguridad; esta herramienta no sustituye a un conservador ni normas de archivo (p. ej. ISO 18911).

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE). Part of the ARA 13xx family (Culture, Memory & Future).
