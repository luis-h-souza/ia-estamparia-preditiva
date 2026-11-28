import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

# 1. Extração via SQL
conn = sqlite3.connect("estamparia.db")
df = pd.read_sql_query(
    "SELECT * FROM telemetria_prensas ORDER BY prensa_id, timestamp", conn
)
conn.close()

# 2. Engenharia de Atributos (Feature Engineering de Chão de Fábrica)
# Criando médias móveis e taxas de variação (delta) por prensa
df["delta_vibracao"] = (
    df.groupby("prensa_id")["vibracao_rms_mms"].diff().fillna(0)
)
df["media_corrente_3h"] = (
    df.groupby("prensa_id")["corrente_motor_amp"]
    .rolling(3)
    .mean()
    .reset_index(0, drop=True)
    .bfill()
)
df["media_vibracao_3h"] = (
    df.groupby("prensa_id")["vibracao_rms_mms"]
    .rolling(3)
    .mean()
    .reset_index(0, drop=True)
    .bfill()
)

# 3. Seleção de Features (X) e Alvo (y)
features = [
    "golpes_hora",
    "golpes_desde_afiacao",
    "corrente_motor_amp",
    "vibracao_rms_mms",
    "temp_mancal_c",
    "taxa_refugo_pct",
    "delta_vibracao",
    "media_corrente_3h",
    "media_vibracao_3h",
]

X = df[features]
y = df["alerta_manutencao"]

# Divisão Treino (80%) e Teste (20%) estratificada
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Treinamento do Modelo (Random Forest com balanceamento de classes)
modelo = RandomForestClassifier(
    n_estimators=150, max_depth=10, class_weight="balanced", random_state=42
)
modelo.fit(X_train, y_train)

# 5. Avaliação
y_pred = modelo.predict(X_test)
print("=== RELATÓRIO DE CLASSIFICAÇÃO (MANUTENÇÃO PREDITIVA) ===")
print(
    classification_report(
        y_test, y_pred, target_names=["Operação Normal", "Alerta Manutenção"]
    )
)

# 6. Gráfico de Importância das Variáveis (ótimo para portfólio/entrevista)
importancias = pd.Series(
    modelo.feature_importances_, index=features
).sort_values(ascending=True)

plt.figure(figsize=(10, 6))
importancias.plot(kind="barh", color="#1f77b4")
plt.title(
    "Fatores Mais Relevantes para Previsão de Desgaste/Falha na Estamparia"
)
plt.xlabel("Importância Relativa no Modelo")
plt.tight_layout()
plt.savefig("importancia_variaveis_prensa.png", dpi=150)
print(
    "Gráfico salvo como 'importancia_variaveis_prensa.png' para o seu GitHub!"
)