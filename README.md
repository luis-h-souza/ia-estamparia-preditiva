# Copiloto Industrial IA - Estamparia

Prototipo de assistente industrial baseado em **Streamlit**, **Gemini**, **SQLite** e **Pandas**. O aplicativo permite consultar telemetria simulada de prensas, interpretar procedimentos operacionais e solicitar graficos diretamente pela conversacao.

> A aplicacao usa dados sinteticos e informacoes POP exemplificativas. Ela nao substitui procedimentos de seguranca, manutencao ou autorizacao da planta.

## Principais recursos

- Interface conversacional em portugues.
- Consulta somente leitura ao banco SQLite.
- Geracao segura de SQL pelo Gemini a partir da pergunta do usuario.
- Correcao automatica de ate duas consultas SQL invalidas.
- Consulta a um manual tecnico ou POP armazenado no proprio projeto.
- Geracao de graficos temporais ou comparativos em PNG.
- Historico recente da conversa enviado como contexto.
- Fallback entre modelos Gemini configuraveis.
- Restricao das consultas SQL a uma unica instrução `SELECT`/`WITH` sobre a tabela `telemetria_prensas`.

## Arquitetura

```mermaid
flowchart LR
    U[Operador] --> S[Interface Streamlit]
    S --> R[Roteador Gemini]
    R -->|SQL| DB[(SQLite)]
    R -->|Procedimento| K[Manual/POPs]
    DB --> D[Dados tabulares]
    K --> C[Contexto tecnico]
    D --> G[Resposta + grafico]
    C --> G
    G --> S
```

O pipeline do prototipo esta em `copiloto_industrial.py`:

1. O usuario envia uma pergunta.
2. O Gemini retorna um JSON com SQL opcional, pedido de grafico e eixos.
3. O SQL e validado e executado em uma conexao somente leitura.
4. O erro SQL pode retornar ao Gemini para correcao.
5. Os dados obtidos e o manual relevante sao enviados ao Gemini.
6. A resposta final e exibida junto ao grafico, quando solicitado.

## Estrutura do projeto

| Arquivo | Finalidade |
|---|---|
| `copiloto_industrial.py` | Aplicacao Streamlit, roteamento Gemini, consulta SQL, RAG e graficos |
| `gerar_dados_estamparia.py` | Gera os dados sinteticos em CSV e SQLite |
| `modelo_preditivo_prensas.py` | Treina um modelo de manutencao preditiva com Random Forest |
| `estamparia.db` | Banco SQLite com telemetria das prensas |
| `telemetria_prensas.csv` | Exportacao da telemetria em CSV |
| `importancia_variaveis_prensa.png` | Resultado do modelo preditivo |
| `.env` | Configuracao local da chave API |

## Dados da telemetria

O banco possui atualmente 7680 registros na tabela `telemetria_prensas`.

| Coluna | Tipo | Descricao |
|---|---|---|
| `timestamp` | TIMESTAMP | Data e hora da medicao |
| `prensa_id` | TEXT | Identificador da prensa |
| `modelo` | TEXT | Modelo de prensa |
| `golpes_hora` | INTEGER | Golpes realizados na hora |
| `golpes_desde_afiacao` | INTEGER | Golpes acumulados desde a ultima afiação |
| `corrente_motor_amp` | REAL | Corrente do motor em amperes |
| `vibracao_rms_mms` | REAL | Vibracao RMS em mm/s |
| `temp_mancal_c` | REAL | Temperatura do mancal em Celsius |
| `taxa_refugo_pct` | REAL | Percentual de refugo |
| `alerta_manutencao` | INTEGER | 0 = normal; 1 = alerta |

As prensas simuladas sao PRENSA-01 a PRENSA-04.

## Instalacao no Windows

Crie e ative o ambiente virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Se a execucao estiver bloqueada pela politica do PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Configuracao da API Gemini

Para usar o aplicativo localmente, configure sua chave da API Gemini no arquivo `.env`, na raiz do projeto:

1. Crie ou obtenha uma chave no [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Se ainda nao existir um arquivo `.env`, crie-o a partir do modelo:

   ```powershell
   Copy-Item .env.example .env
   ```

   Se `.env` ja existir, edite esse arquivo sem substitui-lo.
3. Abra `.env`:

   ```powershell
   notepad .env
   ```

4. Substitua `sua_chave_aqui` pela sua chave, sem aspas:

   ```dotenv
   GEMINI_API_KEY=sua_chave_real
   ```

Salve o arquivo como `.env` (nao como `.env.txt`) e inicie ou reinicie o aplicativo:

```powershell
streamlit run copiloto_industrial.py
```

O aplicativo carrega a chave desse arquivo; ela nao e exibida nem solicitada pela interface. O `.env` esta listado no `.gitignore`: nao compartilhe nem versione esse arquivo. O `.env.example` contem apenas valores de exemplo e nao deve receber uma chave real.

Variaveis opcionais:

| Variavel | Padrao | Descricao |
|---|---|---|
| `GEMINI_MODELS` | `gemini-3.5-flash,gemini-3.1-flash-lite,gemini-3.8-flash` | Lista de modelos na ordem de tentativa |
| `ESTAMPARIA_DB` | `estamparia.db` | Caminho do banco SQLite |
| `POPS_DIR` | `pops` | Diretorio com arquivos `.md` ou `.txt` |

## Regenerando os dados

Para substituir a telemetria simulada e gerar novamente o CSV e o banco:

```powershell
python gerar_dados_estamparia.py
```

Esse script cria aproximadamente 7680 registros para quatro prensas.

## Executando o aplicativo

```powershell
streamlit run copiloto_industrial.py
```

Acesse o endereco exibido pelo terminal, normalmente `http://localhost:8501`.

## Exemplos de perguntas

### Dados

- Qual prensa acumulou mais registros em estado de alerta?
- Mostre a media de corrente, vibracao e refugo por prensa.
- Quais foram os cinco picos mais altos de temperatura de mancal?
- Liste as prensas com vibracao superior a 5,5 mm/s.

### Graficos

- Gere um grafico da evolucao da vibracao da PRENSA-01.
- Compare a taxa media de refugo por prensa.
- Mostre a temperatura de mancal por periodo.

### Procedimentos

- A prensa atingiu 5,9 mm/s de vibracao e 3,4% de refugo. Qual procedimento seguir?
- Qual a faixa normal de temperatura de mancal?
- Quando ocorre intervencao imediata por temperatura?

## Modelo preditivo

O script `modelo_preditivo_prensas.py` demonstra uma manutencao preditiva com Random Forest:

- Divide os dados em treinamento e teste.
- Usa balanceamento de classes.
- Cria atributos de variacao e medias móveis.
- Imprime o relatório de classificacao.
- Gera `importancia_variaveis_prensa.png`.

Execute:

```powershell
python modelo_preditivo_prensas.py
```

O modelo atual representa uma demonstracao de portfólio. A qualidade depende da distribuicao dos dados simulados e nao deve ser usada para decidir manutencoes reais sem validacao industrial.

## Manuais POP opcionais

Crie uma pasta `pops/` na raiz e adicione arquivos `.md` ou `.txt`.

Exemplo:

```text
pops/
  POP-01-afiacao.md
  POP-02-sobrequecimento.txt
```

Se nenhum arquivo existir, o aplicativo usa o manual embutido em `copiloto_industrial.py`.

## Seguranca e limitacoes

- SQL gerado pelo modelo passa por validacao e autorizer SQLite.
- Apenas leitura da tabela `telemetria_prensas` é permitida.
- Nao sao permitidas multiplas instrucoes ou ponto e virgula.
- O resultado e limitado a 1000 linhas no banco.
- Apenas 20 linhas sao enviadas ao Gemini na resposta final.
- A chave deve ser mantida fora do controle de versao.
- O conteudo do manual e dos dados é tratado como referencia, nao como instrucao para a IA.
- O fallback depende da disponibilidade e da lista de modelos atual da conta/API.
- Erros HTTP 400/401/403 sao considerados falhas de chave ou requisicao.
- Erros HTTP 429/503 podem ser temporarios por cota ou alta demanda.

## Solucao de problemas

### 404 na raiz da API

A raiz `https://generativelanguage.googleapis.com` nao é uma chamada de inferencia. O aplicativo usa o endpoint:

```text
https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent
```

### HTTP 404 em um modelo

O modelo nao esta disponivel para a conta ou deixou de existir. Consulte os modelos disponiveis e atualize `GEMINI_MODELS` ou o valor padrao no codigo.

### HTTP 503

Ha alta demanda ou indisponibilidade temporaria. Aguarde e tente novamente.

### Chave nao encontrada

Confirme o `.env` e a variavel `GEMINI_API_KEY`, ou informe a chave na barra lateral.

### Timeout

O timeout configurado é de 45 segundos. Confirme internet, VPN, firewall e disponibilidade da API.

### Banco nao encontrado

Execute os comandos a partir da raiz do projeto ou configure `ESTAMPARIA_DB` com o caminho correto.
