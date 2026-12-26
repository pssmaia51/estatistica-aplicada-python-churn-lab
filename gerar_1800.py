import numpy as np
import pandas as pd


def main(n: int = 1800, seed: int = 2026) -> None:
    rng = np.random.default_rng(seed)

    fidelidade = rng.integers(1, 73, size=n)
    contrato = rng.choice(["Mensal", "Anual", "Dois anos"], size=n, p=[0.58, 0.26, 0.16])
    internet = rng.choice(["Fibra Óptica", "DSL", "Não"], size=n, p=[0.54, 0.34, 0.12])

    fatura = np.clip(
        52.0
        + np.where(internet == "Fibra Óptica", 26.0, np.where(internet == "DSL", 10.0, -14.0))
        + np.where(contrato == "Mensal", 6.0, np.where(contrato == "Anual", 0.0, -4.0))
        + fidelidade * 0.18
        + rng.normal(0, 9.0, size=n),
        22.0,
        135.0,
    )

    log_odds = (
        -2.1
        - 0.048 * fidelidade
        + np.where(contrato == "Mensal", 3.1, np.where(contrato == "Anual", -0.9, -1.9))
        + np.where(internet == "Fibra Óptica", 0.85, np.where(internet == "DSL", 0.05, -0.5))
        + 0.025 * fatura
    )
    prob = 1.0 / (1.0 + np.exp(-log_odds))
    churn = rng.binomial(1, prob)

    df = pd.DataFrame({
        "ID_Cliente": np.arange(1, n + 1),
        "Fidelidade_Meses": fidelidade,
        "Tipo_Contrato": contrato,
        "Servico_Internet": internet,
        "Fatura_Mensal": np.round(fatura, 2),
        "Prob_Estimada": np.round(prob, 4),
        "Churn": churn,
    })

    out = "clientes_churn_1800.csv"
    df.to_csv(out, index=False, encoding="utf-8")
    print(f"[OK] {out} | linhas={len(df)} | taxa_churn={df['Churn'].mean()*100:.2f}%")


if __name__ == "__main__":
    main()