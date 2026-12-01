# Processos de estampagem — referência do protótipo

> Conteúdo técnico geral para demonstração. Não substitui instruções de processo, tryout ou documentação da fábrica.

## Estampagem progressiva

A tira metálica avança por estações sequenciais dentro de uma matriz. Cada golpe executa uma ou mais operações; a peça é separada ou concluída ao longo da sequência.

Variáveis úteis para monitoramento:

- Golpes por minuto ou golpes por hora;
- Sincronismo e repetibilidade do avanço;
- Corrente/consumo do acionamento;
- Vibração e temperatura em mancais;
- Taxa de refugo;
- Paradas curtas e alarmes recorrentes.

Possíveis sintomas: avanço irregular, refugo crescente, ruído/vibração anormal, sobrecarga e parada de ciclo.

## Linha tandem

Peças passam por operações em prensas distintas, normalmente com transferência entre etapas. A disponibilidade e o ritmo de cada prensa afetam a linha.

Variáveis úteis:

- Ciclo de cada prensa;
- Estado de transferência;
- Acúmulo ou falta de peças entre operações;
- Paradas por equipamento e tempo de recuperação.

## Linha transfer

Um sistema de transferência movimenta blanks ou peças entre estações da prensa. A coordenação entre movimento do transfer e ciclo da prensa é crítica.

Variáveis úteis:

- Estado do ciclo;
- Posição ou confirmação de transferência, quando instrumentada;
- Falhas de sincronismo;
- Paradas por ausência de confirmação;
- Refugo após mudança de ferramenta ou ajuste.

## Contexto para a IA

A IA deve evitar afirmar que um sintoma isolado prova uma causa. Exemplo: aumento de corrente pode estar associado a carga de processo, atrito, problema mecânico, condição de ferramenta ou variação operacional. Deve correlacionar sinais, consultar o procedimento e solicitar confirmação humana.
