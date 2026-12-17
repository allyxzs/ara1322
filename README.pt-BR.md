# ARA 1322 · Arquivo de Fotografia Antiga

[English](README.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1322 logo" width="120">

> Cada negativo merece um registro completo e um lar fresco e seco.

Preserva registros e metadados de fotografia antiga, envelope a envelope. Audita registros de catálogo quanto à completude dos metadados e ao risco de preservação pela condição e pela temperatura/umidade de guarda, com notas por registro e próximas ações concretas.

## O que faz

- Completude % sobre 9 campos de metadados por registro.
- Nota de preservação (0–100) por condição, temperatura e umidade relativa, com faixas de risco.
- Lista de ações por registro (completar metadados, resfriar a caixa, reacondicionar frágeis…).

## Demo offline (saída real)

```text
ARA 1322 · Old Photography Archive — offline demo (fictional fixed records)
NEG-01 · Harbour at dawn (1897) — completeness 100%, preservation 95/100 (stable)
NEG-02 · Market square (1904) — completeness 89%, preservation 45/100 (at-risk); Rehouse in acid-free sleeve and handle with gloves; Cool storage from 23C towards 18C or below; Dehumidify from 58% RH towards 35-45%; Complete missing metadata: creator
NEG-03 · Studio portrait (1912) — completeness 100%, preservation 8/100 (critical); Rehouse in acid-free sleeve and handle with gloves; Cool storage from 26C towards 18C or below; Dehumidify from 66% RH towards 35-45%
NEG-04 · Railway station (1926) — completeness 100%, preservation 95/100 (stable); Nitrate film: isolate, cold-store and follow local fire rules
Archive: 4 records, avg completeness 97%, avg preservation 61/100; most urgent: NEG-03.
```

## Entrada de exemplo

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

## Como rodar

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

## Print da interface

![Print da interface](assets/print.png)

## Gráfico

![Gráfico](assets/grafico.svg)

## Testes

```sh
make test
make check   # tests + deterministic chart diff + demo + example
```

Tests cover the core logic, the HTTP API and the trilingual UI/READMEs (same i18n key set in EN/PT/ES, selector, English default, saved preference).

## Privacidade

Local and private: the server binds only to `127.0.0.1:13220`, there is no external network, no CDN, no telemetry and no account. Your input never leaves this machine.

## Limites honestos

As notas são uma heurística local transparente para triagem, não uma avaliação de conservação. Filme de nitrato e mofo exigem manuseio especializado e regras locais de segurança; esta ferramenta não substitui um conservador nem normas de arquivo (ex.: ISO 18911).

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE). Part of the ARA 13xx family (Culture, Memory & Future).
