# Diagnóstico e manutenção preditiva — regras demonstrativas

> Regras conceituais para dataset sintético. Não são limites operacionais de máquinas reais.

## Princípio

Avaliar tendências e correlações, não apenas valores instantâneos. Uma leitura fora do padrão deve ser validada considerando sensor, regime de produção, carga, ferramenta, material e histórico.

## Matriz de sintomas

| Sintoma | Sinais correlacionáveis | Hipóteses a investigar |
|---|---|---|
| Vibração crescente | vibração, temperatura, corrente | desgaste, folga, desalinhamento, lubrificação |
| Temperatura crescente | temperatura, vibração, corrente | atrito, lubrificação, sobrecarga, sensor |
| Corrente crescente | corrente, golpes/hora, vibração | aumento de carga, atrito, processo, acionamento |
| Refugo crescente | refugo, ritmo, setup, posição | alimentação, ferramenta, material, sincronismo |
| Ciclo interrompido | estado de ciclo, alarmes, transfer/posição | sensor, sequência, drive, condição de segurança |

## Regras de interpretação

1. Comparar com baseline da mesma prensa e condição de produção.
2. Usar janelas temporais consistentes; identificar mudanças sustentadas.
3. Verificar qualidade e plausibilidade do sensor.
4. Correlacionar ao menos dois sinais quando possível.
5. Separar sintoma, hipótese e causa confirmada.
6. Recomendar confirmação por inspeção e procedimento autorizado.

## Exemplo de raciocínio

**Observação sintética:** vibração aumenta ao longo de 90 minutos, temperatura do mancal também cresce e a corrente média permanece próxima do baseline.

**Interpretação adequada:** padrão compatível com condição mecânica ou lubrificação a investigar. A telemetria não confirma sozinha a causa.

**Próxima ação:** revisar tendência, verificar alarmes e executar inspeção prevista no plano de manutenção, com equipamento em condição segura e bloqueado quando aplicável.

## Níveis de confiança

- Baixa: um sinal isolado ou dados incompletos;
- Moderada: tendência consistente com dois ou mais sinais;
- Alta: sinais consistentes e confirmação por diagnóstico/inspeção documentada.

A confiança da IA não substitui aprovação de manutenção ou engenharia.
