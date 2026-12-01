# Dicionário de telemetria do protótipo

> Esquema para dados sintéticos usados pela aplicação. Unidades e significados devem ser preservados no dataset.

| Campo | Tipo sugerido | Unidade | Descrição |
|---|---|---|---|
| `timestamp` | datetime ISO 8601 | — | Instante da amostra |
| `prensa_id` | string | — | Identificador, ex. `PRENSA-01` |
| `modelo` | string | — | Perfil sintético da prensa |
| `golpes_hora` | number | golpes/h | Ritmo de produção |
| `golpes_desde_afiacao` | integer | golpes | Contador de referência de ferramenta |
| `corrente_motor_amp` | number | A | Corrente medida/simulada |
| `vibracao_rms_mms` | number | mm/s RMS | Vibração global |
| `temp_mancal_c` | number | °C | Temperatura de mancal |
| `taxa_refugo_pct` | number | % | Percentual de peças rejeitadas |
| `alerta_manutencao` | boolean | — | Flag sintética de alerta |

## Campos adicionais sugeridos para a prensa servo

| Campo | Tipo sugerido | Unidade | Descrição |
|---|---|---|---|
| `posicao_comandada_mm` | number | mm | Referência de posição simulada |
| `posicao_medida_mm` | number | mm | Feedback de posição simulado |
| `erro_posicao_mm` | number | mm | Diferença medida-comandada |
| `estado_ciclo` | string | — | `RUN`, `STOP`, `FAULT`, `SETUP` |
| `codigo_alarme` | string/null | — | Código real capturado ou código sintético `SIM-*` |

## Qualidade de dados

- Não misturar unidade Celsius com Fahrenheit;
- Registrar timezone no timestamp;
- Identificar valores ausentes e sensores desconectados;
- Não interpolar falhas abruptas sem marcar a interpolação;
- Guardar a origem: `SIMULADO`, `FABRICANTE`, `MEDIDO` ou `INFORMADO`;
- Manter o ID da prensa e o contexto de processo em toda consulta.
