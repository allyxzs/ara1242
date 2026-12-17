# ARA 1242 · Panel de Compras

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1242 · Panel de Compras demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1242 logo" width="96" align="left">

**Números y metas de compras en la pared: grandes, honestos y calculados en tu máquina.**

ARA 1242 visualiza los números mensuales de compras frente a tus metas: gasto frente a presupuesto, ahorro y tasa de ahorro, valor medio del pedido, entregas a tiempo, tendencia y progreso de metas (ahorro, puntualidad, adherencia al presupuesto) con alertas. Solo biblioteca estándar de Python, cero dependencias.

<br clear="left">

![Captura de la interfaz](assets/print.png)

## Qué hace

- **Tarjetas KPI**: progreso general de metas, gasto total, ahorro total y puntualidad media, número grande primero.
- **Progreso de metas**: ahorro, puntualidad y adherencia al presupuesto seguidos por separado y combinados.
- **Filas mensuales y alertas**: variación por mes, mejor mes de ahorro, peor variación y alertas cuando una meta se desvía.
- **Página-panel verde lima trilingüe**: interfaz completa EN (por defecto)/PT/ES con selector y preferencia guardada; los campos de meta actualizan el panel y las barras mensuales comparan gasto y presupuesto.

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

```console
$ ./bin/ara1242 demo
ARA 1242 Panel de Compras — demo (meses ficticios) (2026-12-17)
Gasto: 120600.0 / 122500.0 · Uso del presupuesto: 98.45% · orders 273
Ahorro: 9050.0 (6.98%) · on-time 87.67% · trend -3.3%
Metas: overall 86.03% · {'savingsPct': 90.5, 'onTimePct': 97.41, 'budgetAdherencePct': 70.18}
Alerts: on_time_below_goal, savings_goal_not_reached_yet
  2026-07 spend 18200 budget 20000 variance 1800.0
  2026-08 spend 21400 budget 20000 variance -1400.0
  2026-09 spend 19800 budget 20500 variance 700.0
  2026-10 spend 23100 budget 21000 variance -2100.0
  2026-11 spend 20500 budget 21000 variance 500.0
  2026-12 spend 17600 budget 20000 variance 2400.0
```

Tus datos, con el mismo formato que [`exemplo/meses.json`](exemplo/meses.json):

```console
./bin/ara1242 panel exemplo/meses.json
```

## Cómo ejecutarlo

```console
./bin/ara1242 serve        # http://127.0.0.1:12420
./bin/ara1242 demo
./bin/ara1242 panel exemplo/meses.json
./bin/ara1242 grafico assets/grafico.svg
./bin/ara1242 --version
make check
```

Cero dependencias, solo biblioteca estándar. La página es trilingüe: inglés por defecto, selector EN/PT/ES visible y preferencia guardada en `localStorage`.

## API

- `GET /` — interfaz web trilingüe
- `GET /api/health` → `{"ok":true,"agente":"ara1242","porta":12420}`
- `GET /api/demo` — resultado de la demo determinista en JSON
- `POST /api/panel` — cifras mensuales en JSON → KPI, progreso de metas, alertas

## Pruebas

Ejecuta `make check`: pruebas unitarias/de integración (incluidas claves i18n EN/PT/ES iguales, selector + `localStorage` y los tres README enlazados), diff del gráfico determinista, demo y comando principal sobre el archivo de ejemplo, todo sin conexión.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1`, sin cuenta, telemetría, CDN ni red externa, y tus datos nunca salen de esta máquina.

## Límites honestos

Solo panel descriptivo, **no es asesoramiento financiero**. Refleja exactamente las cifras introducidas: errores de entrada, impuestos ocultos o cláusulas contractuales no se detectarán aquí. Las metas son tuyas para definir e interpretar; revisa las cifras de origen antes de actuar.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Parte de la familia ARA (12xx — Trabajo, Negocios y Producción).
