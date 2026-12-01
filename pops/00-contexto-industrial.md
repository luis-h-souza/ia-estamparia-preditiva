# Contexto industrial — estamparia

> **Natureza do conteúdo:** cenário demonstrativo sintético, criado para portfólio e entrevista técnica.  
> **Referência de contexto:** estamparia automotiva de médio/grande porte, inspirada em informações públicas sobre operações como a LICAV.  
> **Não é:** documentação interna da LICAV, manual oficial Schuler/Mahnke, nem dado operacional real.

## Perfil de operação

O cenário representa uma fábrica de componentes estampados para os setores automotivo, linha branca, duas rodas e energia. O parque de referência inclui prensas com capacidades variadas e processos:

- Estampagem progressiva;
- Linhas tandem;
- Linhas transfer.

A operação envolve ciclos repetitivos, alimentação de tira ou blanks, ferramental/matriz, lubrificação, acionamento mecânico ou servoacionado, sensores de processo e sistemas de segurança.

## Prensas de demonstração

### PRENSA-01 — mecânica, referência Mahnke 315 t

- Classe: prensa mecânica de estampagem;
- Capacidade nominal de referência: 315 toneladas;
- Processo demonstrativo: progressivo;
- Acionamento: mecânico, com transmissão representada de forma genérica;
- Telemetria simulada: golpes/hora, corrente do motor, vibração RMS, temperatura de mancal, taxa de refugo e estado de manutenção.

### PRENSA-02 — servo, referência Schuler TSD 800

- Classe: prensa servo de grande porte;
- Capacidade nominal de referência: 800 toneladas;
- Processo demonstrativo: transfer/tandem, conforme cenário;
- Acionamento: servoacionado;
- Telemetria simulada: golpes/hora, corrente/consumo do acionamento, vibração, temperatura, posição comandada/medida (quando simulada), taxa de refugo e alarmes.

> Os nomes e capacidades são referências de cenário. Os dados, configurações, alarmes e procedimentos deste pacote são fictícios e não descrevem a configuração real de nenhuma máquina.

## Objetivo do copiloto

O copiloto deve:

1. Identificar a prensa e o processo envolvidos;
2. Interpretar tendências e relações entre sinais;
3. Recuperar conhecimento nos arquivos Markdown;
4. Explicar hipóteses com evidências disponíveis;
5. Sugerir inspeções e verificações seguras;
6. Recomendar escalonamento quando a condição exigir técnico habilitado.

## Limites

- Não declarar diagnóstico definitivo apenas por correlação de sensores;
- Não recomendar contornar intertravamentos, cortinas de luz, proteções ou comandos de segurança;
- Não orientar intervenção com energia presente;
- Não inventar códigos de fabricante;
- Diferenciar sempre dados observados, simulados e hipóteses.
