# Perfil de máquina — PRENSA-01

> **Perfil demonstrativo sintético.** Referência de capacidade/família inspirada em prensa Mahnke 315 t. Não é manual nem especificação oficial do fabricante.

## Identificação

- ID lógico: `PRENSA-01`
- Tipo: prensa mecânica de estampagem
- Capacidade de referência: 315 t
- Processo de demonstração: progressivo
- Linha: `LINHA-PROG-01`
- Status inicial: operacional

## Instrumentação simulada

| Tag | Unidade | Descrição |
|---|---:|---|
| `golpes_hora` | golpes/h | Ritmo de produção |
| `corrente_motor_amp` | A | Corrente do motor principal |
| `vibracao_rms_mms` | mm/s | Vibração global RMS em ponto de mancal |
| `temp_mancal_c` | °C | Temperatura de mancal |
| `taxa_refugo_pct` | % | Refugo observado no período |
| `alerta_manutencao` | booleano | Indicador sintético de manutenção |

## Baseline inicial para simulação

Os valores abaixo são **parâmetros de geração de dados**, não limites de engenharia nem recomendações de operação.

- Corrente de referência simulada: 42 A;
- Vibração de referência simulada: 2,2 mm/s RMS;
- Temperatura de referência simulada: 48 °C;
- Taxa de refugo de referência simulada: 0,8%;
- Ritmo nominal demonstrativo: 3.000 golpes/h.

Use esses valores apenas para criar curvas de tendência e casos de teste. Em equipamento real, limites devem vir do fabricante, análise de risco, medição de baseline e validação de engenharia.

## Casos de falha para demonstração

- `SIM-MEC-001`: tendência de vibração crescente;
- `SIM-MEC-002`: elevação de temperatura de mancal;
- `SIM-DRV-001`: sobrecorrente simulada do acionamento;
- `SIM-PRO-001`: aumento de refugo associado a instabilidade do processo.

## Resposta esperada do copiloto

Ao detectar uma tendência, informar:

1. Quais sinais mudaram;
2. Em que janela temporal;
3. Qual hipótese é compatível, sem tratá-la como certeza;
4. Quais inspeções autorizadas podem confirmar a hipótese;
5. Quando interromper o uso e acionar manutenção/engenharia.
