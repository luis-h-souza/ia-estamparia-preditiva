import sqlite3
import numpy as np
import pandas as pd

np.random.seed(42)

# Configuração das prensas da linha de estamparia
prensas = [
    {"id": "PRENSA-01", "modelo": "Excêntrica 160T", "limite_golpes": 85000},
    {"id": "PRENSA-02", "modelo": "Excêntrica 250T", "limite_golpes": 95000},
    {"id": "PRENSA-03", "modelo": "Hidráulica 300T", "limite_golpes": 110000},
    {"id": "PRENSA-04", "modelo": "Servo-Prensa 200T", "limite_golpes": 100000},
]

# Gerando registros de hora em hora durante 180 dias (~6 meses)
datas = pd.date_range(start="2026-05-01 06:00:00", periods=180 * 16, freq="1h")
registros = []

for prensa in prensas:
  golpes_acumulados = np.random.randint(0, 20000)
  manutencoes = 0

  for dt in datas:
    # Simula operação em 2 turnos (06h às 22h)
    if dt.hour < 6 or dt.hour >= 22:
      continue

    # Golpes realizados naquela hora (entre 1.200 e 1.800 golpes/hora)
    golpes_hora = np.random.randint(1200, 1800)
    golpes_acumulados += golpes_hora

    # Fator de desgaste (0.0 = recém-afiado, 1.0 = limite da ferramenta)
    desgaste = golpes_acumulados / prensa["limite_golpes"]

    # Variáveis físicas influenciadas pelo desgaste + ruído operacional
    corrente_amp = (
        42.0 + (desgaste**1.6) * 18.0 + np.random.normal(0, 1.2)
    )
    vibracao_mms = (
        1.8 + (desgaste**2.0) * 4.5 + np.random.normal(0, 0.25)
    )
    temp_mancal_c = 48.0 + (desgaste * 22.0) + np.random.normal(0, 1.5)

    # Taxa de refugo (%) aumenta quando o estampo perde o fio
    taxa_refugo_pct = max(
        0.1, (desgaste**2.2) * 4.8 + np.random.normal(0, 0.2)
    )

    # Alvo (Target): 1 = Risco Alto / Necessidade Imediata de Afiação ou Falha Iminente
    falha_iminente = (
        1
        if (desgaste >= 0.88 or vibracao_mms > 5.8 or temp_mancal_c > 72.0)
        else 0
    )

    registros.append({
        "timestamp": dt,
        "prensa_id": prensa["id"],
        "modelo": prensa["modelo"],
        "golpes_hora": golpes_hora,
        "golpes_desde_afiacao": golpes_acumulados,
        "corrente_motor_amp": round(corrente_amp, 2),
        "vibracao_rms_mms": round(vibracao_mms, 2),
        "temp_mancal_c": round(temp_mancal_c, 2),
        "taxa_refugo_pct": round(taxa_refugo_pct, 2),
        "alerta_manutencao": falha_iminente,
    })

    # Simula parada para troca/afiação de estampo quando passa do limite
    if desgaste >= 1.02:
      golpes_acumulados = 0
      manutencoes += 1

df = pd.DataFrame(registros)

# 1. Salva em CSV
df.to_csv("telemetria_prensas.csv", index=False)

# 2. Salva em Banco de Dados SQL (SQLite - mesma sintaxe padrão do PostgreSQL)
conn = sqlite3.connect("estamparia.db")
df.to_sql("telemetria_prensas", conn, if_exists="replace", index=False)
conn.close()

print(f"Base gerada com sucesso! Total de registros: {len(df)}")
print(f"Distribuição de alertas:\n{df['alerta_manutencao'].value_counts()}")