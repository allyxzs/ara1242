# ARA 1242 · Painel de Compras

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1242 · Painel de Compras demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1242 logo" width="96" align="left">

**Números e metas de compras na parede — grandes, honestos e calculados na sua máquina.**

O ARA 1242 visualiza os números mensais de compras contra suas metas: gasto versus orçamento, economia e taxa de economia, valor médio do pedido, entregas no prazo, tendência e progresso das metas (economia, pontualidade, aderência ao orçamento) com alertas. Só biblioteca padrão do Python, zero dependências.

<br clear="left">

![Print da interface](assets/print.png)

## O que faz

- **Cartões de KPI** — progresso geral das metas, gasto total, economia total e pontualidade média, número grande primeiro.
- **Progresso das metas** — economia, pontualidade e aderência ao orçamento acompanhadas separadas e combinadas.
- **Linhas mensais e alertas** — variação por mês, melhor mês de economia, pior variação e alertas quando uma meta escorrega.
- **Página-painel verde-limão trilíngue** — interface completa EN (padrão)/PT/ES com seletor e preferência salva; os campos de meta atualizam o painel e as barras mensais comparam gasto e orçamento.

![Gráfico gerado pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1242 demo
ARA 1242 Painel de Compras — demo (meses fictícios) (2026-12-17)
Gasto: 120600.0 / 122500.0 · Uso do orçamento: 98.45% · orders 273
Economia: 9050.0 (6.98%) · on-time 87.67% · trend -3.3%
Metas: overall 86.03% · {'savingsPct': 90.5, 'onTimePct': 97.41, 'budgetAdherencePct': 70.18}
Alerts: on_time_below_goal, savings_goal_not_reached_yet
  2026-07 spend 18200 budget 20000 variance 1800.0
  2026-08 spend 21400 budget 20000 variance -1400.0
  2026-09 spend 19800 budget 20500 variance 700.0
  2026-10 spend 23100 budget 21000 variance -2100.0
  2026-11 spend 20500 budget 21000 variance 500.0
  2026-12 spend 17600 budget 20000 variance 2400.0
```

Seus dados, no mesmo formato de [`exemplo/meses.json`](exemplo/meses.json):

```console
./bin/ara1242 panel exemplo/meses.json
```

## Como rodar

```console
./bin/ara1242 serve        # http://127.0.0.1:12420
./bin/ara1242 demo
./bin/ara1242 panel exemplo/meses.json
./bin/ara1242 grafico assets/grafico.svg
./bin/ara1242 --version
make check
```

Zero dependências, só biblioteca padrão. A página é trilíngue: inglês padrão, seletor EN/PT/ES visível e preferência salva em `localStorage`.

## API

- `GET /` — interface web trilíngue
- `GET /api/health` → `{"ok":true,"agente":"ara1242","porta":12420}`
- `GET /api/demo` — resultado da demo determinística em JSON
- `POST /api/panel` — números mensais em JSON → KPIs, progresso de metas, alertas

## Testes

Rode `make check`: testes unitários/de integração (incluindo chaves i18n EN/PT/ES iguais, seletor + `localStorage` e os três READMEs linkados), diff do gráfico determinístico, demo e comando principal no arquivo de exemplo — tudo offline.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, sem conta, telemetria, CDN ou rede externa, e seus dados nunca saem desta máquina.

## Limites honestos

Painel descritivo apenas, **não é aconselhamento financeiro**. Reflete exatamente os números inseridos — erros de entrada, impostos ocultos ou cláusulas contratuais não serão detectados aqui. As metas são suas para definir e interpretar; confira os números de origem antes de agir.

## Licença

MIT — Copyright (c) 2026 allyxzs. Parte da família ARA (12xx — Trabalho, Negócios & Produção).
