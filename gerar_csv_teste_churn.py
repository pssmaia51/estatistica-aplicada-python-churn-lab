import numpy as np
import pandas as pd


def gerar_csv_churn_teste(caminho_csv: str = "clientes_churn_teste.csv", n: int = 800, seed: int = 101) -> None:
    rng = np.random.default_rng(seed)

    tempo_casa_meses = rng.integers(1, 61, size=n)
    plano = rng.choice(["Mensal", "Anual", "Bienal"], size=n, p=[0.55, 0.30, 0.15])
    tecnologia = rng.choice(["Fibra", "Cabo", "Sem_Internet"], size=n, p=[0.50, 0.35, 0.15])
    fatura_mensal = np.clip(
        55.0
        + np.where(tecnologia == "Fibra", 28.0, np.where(tecnologia == "Cabo", 12.0, -15.0))
        + tempo_casa_meses * 0.15
        + rng.normal(0, 10, size=n),
        25.0,
        140.0,
    )

    log_odds = (
        -1.8
        - 0.04 * tempo_casa_meses
        + np.where(plano == "Mensal", 2.2, np.where(plano == "Bienal", -1.2, 0.0))
        + np.where(tecnologia == "Fibra", 0.7, -0.3)
        + 0.015 * fatura_mensal
    )
    prob = 1 / (1 + np.exp(-log_odds))
    churn = rng.binomial(1, prob)

    df_teste = pd.DataFrame({
        "Tempo_Casa_Meses": tempo_casa_meses,
        "Fatura_Mensal": np.round(fatura_mensal, 2),
        "Tipo_Plano": plano,
        "Tecnologia": tecnologia,
        "Churn": churn,
    })

    # Salva em CSV padrão (vírgula, UTF-8, sem índice)
    df_teste.to_csv(caminho_csv, sep=",", index=False, encoding="utf-8")
    print(f"[OK] Gerado {caminho_csv} ({len(df_teste)} linhas | Churn={df_teste['Churn'].mean()*100:.2f}%)")


if __name__ == "__main__":
    gerar_csv_churn_teste()