# Códigos e alarmes simulados

> **Importante:** todos os códigos `SIM-*` são identificadores criados para o protótipo. Não são códigos oficiais Schuler, Mahnke, Siemens, Rockwell, ABB, Mitsubishi ou de qualquer fabricante.

## SIM-DRV-001 — Sobrecarga simulada do acionamento

- Equipamento de referência: PRENSA-01
- Subsistema: acionamento principal
- Severidade demonstrativa: alta
- Descrição: corrente do motor acima da faixa sintética por uma janela definida no dataset.
- Evidências possíveis: corrente elevada, redução de golpes/hora, parada ou alerta.
- Hipóteses: aumento de carga, atrito, condição mecânica anormal ou variação de processo.
- Verificações: consultar histórico do drive/supervisório; verificar condição de processo e inspeções previstas no procedimento local.
- Escalonamento: se a falha persistir ou houver ruído, aquecimento ou parada recorrente, manter equipamento fora de operação até avaliação autorizada.
- Ação proibida: aumentar limite de corrente ou resetar repetidamente sem identificar a causa.

## SIM-MEC-001 — Tendência de vibração crescente

- Equipamento de referência: PRENSA-01
- Subsistema: conjunto mecânico/mancal
- Severidade demonstrativa: média a alta, conforme tendência e contexto
- Descrição: vibração RMS cresce em relação ao baseline sintético.
- Evidências possíveis: vibração crescente, temperatura correlacionada ou alteração de ruído.
- Hipóteses: folga, desalinhamento, desgaste, lubrificação inadequada ou mudança de condição de montagem.
- Verificações: comparar tendência e ponto de medição; inspecionar conforme plano de manutenção e procedimento de bloqueio.
- Escalonamento: vibração abrupta, ruído severo ou instabilidade exige parada segura e avaliação técnica.

## SIM-MEC-002 — Temperatura de mancal elevada

- Equipamento de referência: PRENSA-01
- Subsistema: mancal/lubrificação
- Severidade demonstrativa: alta se a tendência for rápida ou acompanhada por outros sintomas
- Descrição: temperatura supera a banda sintética do dataset.
- Evidências possíveis: temperatura crescente, vibração, alteração de corrente ou alarme de lubrificação.
- Hipóteses: lubrificação insuficiente, atrito, sobrecarga ou falha do sensor.
- Verificações: validar sensor e tendência; conferir sistema de lubrificação conforme procedimento.
- Escalonamento: temperatura anormal persistente requer avaliação antes de retomar produção.

## SIM-SRV-001 — Erro de posição servo

- Equipamento de referência: PRENSA-02
- Subsistema: servoacionamento/controle de posição
- Severidade demonstrativa: alta
- Descrição: diferença persistente entre posição comandada e medida simulada.
- Evidências possíveis: erro de posição, ciclo interrompido ou redução de produção.
- Hipóteses: problema de feedback, sincronismo, carga, parametrização ou condição mecânica.
- Verificações: registrar código real exibido pelo drive/controle; consultar documentação específica; encaminhar para especialista de automação.
- Ação proibida: alterar parâmetros de servo ou bypass de intertravamento sem procedimento autorizado.

## SIM-TRF-001 — Falta de confirmação do transfer

- Equipamento de referência: PRENSA-02
- Subsistema: transferência/automação
- Severidade demonstrativa: alta
- Descrição: o ciclo não recebe a confirmação simulada de posição/transferência.
- Evidências possíveis: parada de ciclo, sensor sem mudança de estado ou sequência incompleta.
- Hipóteses: sensor, atuador, comunicação, peça fora de posição ou sequência interrompida.
- Verificações: consultar diagnóstico do PLC e sequência prevista; inspeção somente conforme procedimento seguro.
- Ação proibida: forçar entrada/saída ou ignorar confirmação de segurança.

## SIM-PRO-001 — Refugo crescente em progressivo

- Equipamento de referência: PRENSA-01
- Subsistema: processo/ferramental/alimentação
- Severidade demonstrativa: média
- Descrição: taxa de refugo cresce em janela de produção.
- Evidências possíveis: refugo elevado, variação de ritmo e mudança de corrente.
- Hipóteses: alimentação irregular, desgaste de ferramenta, material fora de condição ou ajuste de processo.
- Verificações: correlacionar lote/material, estação, ferramenta, alimentação e horário.
- Escalonamento: qualidade e processo devem validar antes de liberar produto.

## SIM-PRO-002 — Refugo após mudança de condição

- Equipamento de referência: PRENSA-02
- Subsistema: processo/transfer
- Severidade demonstrativa: média
- Descrição: refugo aumenta após mudança simulada de ferramenta, setup ou condição de ciclo.
- Evidências possíveis: refugo em degrau, alteração de ciclo e divergência de posição.
- Hipóteses: setup, sincronismo, transferência ou condição do material.
- Verificações: revisar registro de setup e inspeção de primeira peça conforme procedimento da fábrica.
