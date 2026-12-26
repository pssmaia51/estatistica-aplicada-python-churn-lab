import os
import sys
import warnings

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from sklearn.metrics import brier_score_loss, classification_report, roc_auc_score
from statsmodels.stats.outliers_influence import variance_inflation_factor

warnings.filterwarnings("ignore")


# ==========================================
# 1. GERADOR DE DADOS (CONNECTA TELECOM)
# ==========================================
def gerar_dados_connecta(num_clientes: int = 2000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    fidelidade_meses = rng.integers(1, 73, size=num_clientes)
    tipo_contrato = rng.choice(
        ["Mensal", "Anual", "Dois anos"], size=num_clientes, p=[0.60, 0.25, 0.15]
    )
    servico_internet = rng.choice(
        ["Fibra Óptica", "DSL", "Não"], size=num_clientes, p=[0.55, 0.35, 0.10]
    )

    fatura_base = {
        "Mensal": rng.normal(60, 20),
        "Anual": rng.normal(70, 25),
        "Dois anos": rng.normal(80, 25),
    }
    fatura_mensal = np.clip(
        [
            fatura_base[c] + fidelidade_meses[i] * 0.2 + rng.normal(0, 5)
            for i, c in enumerate(tipo_contrato)
        ],
        20,
        120,
    )

    log_odds = (
        -2.5
        - 0.05 * fidelidade_meses
        + np.where(
            tipo_contrato == "Mensal", 3.0, np.where(tipo_contrato == "Anual", -1.5, -2.5)
        )
        + np.where(servico_internet == "Fibra Óptica", 0.8, -0.5)
        + 0.03 * fatura_mensal
    )
    prob_churn = 1 / (1 + np.exp(-log_odds))
    churn = rng.binomial(1, prob_churn)

    return pd.DataFrame(
        {
            "ID_Cliente": np.arange(1, num_clientes + 1),
            "Fidelidade_Meses": fidelidade_meses,
            "Tipo_Contrato": tipo_contrato,
            "Servico_Internet": servico_internet,
            "Fatura_Mensal": fatura_mensal,
            "Churn": churn,
        }
    )


# ==========================================
# 2. MOTOR DE MODELAGEM E AUDITORIA LOGIT
# ==========================================
def executar_auditoria_logit(df: pd.DataFrame, formula: str, target_col: str, nome_estudo: str):
    print("\n" + "=" * 70)
    print(f" EXECUTANDO MODELAGEM E AUDITORIA: {nome_estudo}")
    print("=" * 70)
    print(f"Base: {len(df)} registros | Taxa de {target_col}: {df[target_col].mean()*100:.2f}%")
    print(f"Fórmula: {formula}\n")

    try:
        modelo = smf.logit(formula, data=df).fit(disp=False)
    except Exception as e:
        print(f"[ERRO] Falha ao ajustar o modelo Logit: {e}")
        return

    print(f"Convergência: {modelo.converged} | Pseudo R²: {modelo.prsquared:.4f} | LLR p-value: {modelo.llr_pvalue:.2e}")

    # VIF
    exog_df = pd.DataFrame(modelo.model.exog, columns=modelo.model.exog_names)
    vif_rows = []
    for i, col in enumerate(exog_df.columns):
        if col == "Intercept":
            continue
        vif_val = variance_inflation_factor(exog_df.values, i)
        alerta = "⚠️ ALTO" if vif_val > 5 else "OK"
        vif_rows.append({"Variável": col, "VIF": round(vif_val, 3), "Status": alerta})
    df_vif = pd.DataFrame(vif_rows)

    print("\n--- 1. Diagnóstico de Colinearidade (VIF) ---")
    print(df_vif.to_string(index=False))

    # Odds Ratio
    params = modelo.params
    conf = modelo.conf_int()
    df_or = pd.DataFrame(
        {
            "beta": params,
            "OR": np.exp(params),
            "IC_95_inf": np.exp(conf[0]),
            "IC_95_sup": np.exp(conf[1]),
            "p_valor": modelo.pvalues,
        }
    ).round(4)

    print("\n--- 2. Coeficientes e Razão de Chances (Odds Ratio) ---")
    print(df_or.to_string())

    # Efeitos Marginais Médios (AME)
    margeff = modelo.get_margeff(at="overall")
    print("\n--- 3. Efeitos Marginais Médios (AME - variação em p.p.) ---")
    print(margeff.summary().tables[1])

    # Discriminação e Calibração
    y_true = df[target_col].values
    y_prob = modelo.predict(df).values
    y_pred = (y_prob >= 0.5).astype(int)

    auc = roc_auc_score(y_true, y_prob)
    brier = brier_score_loss(y_true, y_prob)

    print("\n--- 4. Discriminação e Calibração ---")
    print(f"ROC-AUC:     {auc:.4f}")
    print(f"Brier Score: {brier:.4f}")
    print("\nRelatório de Classificação (corte = 0.5):")
    print(classification_report(y_true, y_pred, target_names=["Classe 0", "Classe 1"]))

    # Opção de exportar resumo em Markdown
    salvar = input("\nDeseja exportar este resumo técnico para um arquivo .md? (s/n): ").strip().lower()
    if salvar == "s":
        nome_arq = f"relatorio_{nome_estudo.lower().replace(' ', '_')}.md"
        with open(nome_arq, "w", encoding="utf-8") as f:
            f.write(f"# Relatório Técnico — {nome_estudo}\n\n")
            f.write(f"- **Registros:** {len(df)}\n")
            f.write(f"- **Taxa de {target_col}:** {df[target_col].mean()*100:.2f}%\n")
            f.write(f"- **Pseudo R²:** {modelo.prsquared:.4f} | **ROC-AUC:** {auc:.4f} | **Brier Score:** {brier:.4f}\n\n")
            f.write("## VIF (Colinearidade)\n```\n" + df_vif.to_string(index=False) + "\n```\n\n")
            f.write("## Odds Ratio\n```\n" + df_or.to_string() + "\n```\n\n")
            f.write("## Efeitos Marginais Médios (AME)\n```\n" + str(margeff.summary()) + "\n```\n")
        print(f"[OK] Arquivo salvo com sucesso em: {os.path.abspath(nome_arq)}")


# ==========================================
# 3. OPÇÃO 2: CARREGAR ARQUIVO EXTERNO
# ==========================================
def fluxo_arquivo_externo():
    caminho = input("\nDigite o caminho do arquivo (.csv ou .xlsx): ").strip().strip('"')
    if not os.path.exists(caminho):
        print(f"[ERRO] Arquivo não encontrado: {caminho}")
        return

    try:
        if caminho.lower().endswith(".csv"):
            sep = input("Separador do CSV (Enter para ',' ou digite ';'): ").strip() or ","
            df = pd.read_csv(caminho, sep=sep)
        elif caminho.lower().endswith((".xlsx", ".xls")):
            df = pd.read_excel(caminho)
        else:
            print("[ERRO] Formato não suportado. Use .csv ou .xlsx.")
            return
    except Exception as e:
        print(f"[ERRO] Não foi possível ler o arquivo: {e}")
        return

    print(f"\nArquivo carregado! Dimensões: {df.shape[0]} linhas x {df.shape[1]} colunas.")
    print("Colunas disponíveis:")
    for i, col in enumerate(df.columns):
        print(f"  [{i}] {col} ({df[col].dtype})")

    target_col = input("\nDigite o NOME exato da coluna alvo binária (0/1): ").strip()
    if target_col not in df.columns:
        print("[ERRO] Coluna alvo não encontrada.")
        return

    # Garantir que o alvo seja 0/1 e remover nulos nas colunas selecionadas
    valores_unicos = sorted(df[target_col].dropna().unique())
    if len(valores_unicos) != 2 or set(valores_unicos) != {0, 1}:
        print(f"[ERRO] A coluna '{target_col}' precisa ser binária (0 e 1). Encontrados: {valores_unicos}")
        return

    features_input = input(
        "Digite os nomes das variáveis explicativas separados por vírgula\n"
        "(Ex: Idade, Renda, Tipo_Plano): "
    ).strip()
    features = [f.strip() for f in features_input.split(",") if f.strip() in df.columns]

    if not features:
        print("[ERRO] Nenhuma variável válida selecionada.")
        return

    df_clean = df[[target_col] + features].dropna().copy()
    termos = []
    for col in features:
        if df_clean[col].dtype == "object" or str(df_clean[col].dtype) == "category":
            termos.append(f"C({col})")
        else:
            termos.append(col)

    formula = f"{target_col} ~ " + " + ".join(termos)
    executar_auditoria_logit(df_clean, formula, target_col, "Nova Analise Churn")


# ==========================================
# 4. MENU PRINCIPAL INTERATIVO (CLI)
# ==========================================
def menu_principal():
    while True:
        print("\n" + "=" * 55)
        print("   CONNECTA TELECOM — ANALISADOR DE CHURN (CLI)")
        print("=" * 55)
        print("[1] Rodar análise padrão (Connecta Telecom - sintético)")
        print("[2] Carregar novo arquivo (.csv / .xlsx) para análise")
        print("[0] Sair")
        print("=" * 55)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            df_churn = gerar_dados_connecta()
            formula_padrao = (
                "Churn ~ Fidelidade_Meses + Fatura_Mensal "
                "+ C(Tipo_Contrato, Treatment('Anual')) "
                "+ C(Servico_Internet, Treatment('Não'))"
            )
            executar_auditoria_logit(df_churn, formula_padrao, "Churn", "Connecta Telecom")
        elif opcao == "2":
            fluxo_arquivo_externo()
        elif opcao == "0":
            print("\nEncerrando o programa. Até a próxima!")
            sys.exit(0)
        else:
            print("\n[AVISO] Opção inválida. Digite 1, 2 ou 0.")


if __name__ == "__main__":
    menu_principal()