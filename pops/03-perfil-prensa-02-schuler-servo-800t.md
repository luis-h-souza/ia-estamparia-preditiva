# Perfil de máquina — PRENSA-02

> **Perfil demonstrativo sintético.** Referência conceitual a uma prensa servo Schuler TSD 800 de 800 t. Este documento não contém dados reais, alarmes ou parâmetros oficiais da Schuler.

## Identificação

- ID lógico: `PRENSA-02`
- Tipo: prensa servo de estampagem
- Capacidade de referência: 800 t
- Processo demonstrativo: transfer/tandem
- Linha: `LINHA-SERVO-01`
- Status inicial: operacional

## Instrumentação simulada

| Tag | Unidade | Descrição |
|---|---:|---|
| `golpes_hora` | golpes/h | Ritmo de produção |
| `corrente_motor_amp` | A | Indicador sintético de carga do acionamento |
| `vibracao_rms_mms` | mm/s | Vibração global RMS |
| `temp_mancal_c` | °C | Temperatura de mancal |
| `posicao_comandada_mm` | mm | Posição de referência simulada |
| `posicao_medida_mm` | mm | Posição medida simulada |
| `taxa_refugo_pct` | % | Refugo observado no período |
| `alerta_manutencao` | booleano | Indicador sintético |

## Baseline inicial para simulação

Os valores abaixo são **apenas parâmetros fictícios do dataset**:

- Corrente de referência demonstrativa: 68 A;
- Vibração de referência simulada: 2,0 mm/s RMS;
- Temperatura de referência simulada: 46 °C;
- Erro de posição típico simulado: ±0,15 mm;
- Taxa de refugo de referência simulada: 0,6%;
- Ritmo nominal demonstrativo: 2.400 golpes/h.

Não usar esses números como limites de segurança, configuração de drive ou especificação de prensa real.

## Casos de falha para demonstração

- `SIM-SRV-001`: diferença persistente entre posição comandada e medida;
- `SIM-SRV-002`: elevação de carga/corrente durante o ciclo;
- `SIM-TRF-001`: ausência simulada de confirmação do transfer;
- `SIM-PRO-002`: aumento de refugo após mudança de condição de processo.

## Resposta esperada do copiloto

A IA deve diferenciar problema de acionamento, sincronismo, transferência e processo. Se não houver tags suficientes para distinguir causas, deve declarar a limitação e pedir inspeção/diagnóstico do sistema de controle por profissional habilitado.
