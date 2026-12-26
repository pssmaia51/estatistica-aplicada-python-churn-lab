# 📊 Laboratório de Estatística Aplicada em Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Análise%20de%20Dados-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Computação%20Numérica-013243?logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-Estatística-8CAAE6?logo=scipy&logoColor=white)
![Statsmodels](https://img.shields.io/badge/Statsmodels-Modelagem%20Estatística-blue)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Dashboard-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Interface-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Interatividade-F7DF1E?logo=javascript&logoColor=black)
![PowerShell](https://img.shields.io/badge/PowerShell-CLI-5391FE?logo=powershell&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-orange)

> Laboratório de estatística aplicada, inferência estatística, regressão linear, regressão logística, auditoria de modelos e análise preditiva de churn, com evolução para uma CLI interativa e um dashboard web.

---

## 📑 Sumário

- [Sobre o Projeto](#-sobre-o-projeto)
- [Objetivos](#-objetivos)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Arquitetura do Projeto](#-arquitetura-do-projeto)
- [Jornada do Laboratório](#-jornada-do-laboratório)
  - [Fase 1 — Comparação de Grupos](#fase-1--comparação-de-grupos-e-premissas)
  - [Fase 2 — Regressão Linear](#fase-2--regressão-linear-simples)
  - [Fase 3 — Regressão Logística](#fase-3--regressão-logística-e-auditoria-de-churn)
  - [Fase 4 — Relatório Executivo](#fase-4--relatório-executivo-para-diretoria)
  - [Fase 5 — CLI Interativa](#fase-5--cli-interativa-no-powershell)
  - [Fase 6 — Dashboard Web](#fase-6--dashboard-web-interativo)
- [Resultados Estatísticos](#-resultados-estatísticos)
- [Governança e Boas Práticas](#-governança-e-boas-práticas)
- [Instalação e Execução](#-instalação-e-execução)
- [Estrutura do Repositório](#-estrutura-do-repositório)
- [Testes e Validação](#-testes-e-validação)
- [Roadmap](#-roadmap)
- [Competências Desenvolvidas](#-competências-desenvolvidas)
- [Considerações Finais](#-considerações-finais)

---

## 🎯 Sobre o Projeto

O Laboratório de Estatística Aplicada em Python foi desenvolvido como uma jornada prática de evolução do conhecimento estatístico, partindo de testes de hipóteses e comparações entre grupos até a construção de modelos preditivos e ferramentas interativas de apoio à decisão.

O projeto integra conceitos de:

- Estatística descritiva e inferencial.
- Testes de hipóteses.
- Verificação de premissas estatísticas.
- Regressão linear simples.
- Regressão logística.
- Diagnóstico de resíduos.
- Erros-padrão robustos.
- Análise de multicolinearidade.
- Avaliação de modelos preditivos.
- Discriminação e calibração probabilística.
- Interpretação de efeitos marginais.
- Análise de churn.
- Inteligência de negócios.
- Governança de modelos estatísticos.
- Desenvolvimento de ferramentas locais.

A jornada foi estruturada para conectar o conhecimento matemático e estatístico à aplicação prática em cenários empresariais.

### Estudo de caso: Connecta Telecom

A Connecta Telecom representa uma empresa fictícia de telecomunicações utilizada como cenário para estudar o comportamento de cancelamento de clientes.

O objetivo é identificar fatores associados ao churn, estimar probabilidades de cancelamento e transformar os resultados estatísticos em informações úteis para as áreas de negócio.

> As bases utilizadas nos estudos de churn são sintéticas e possuem finalidade educacional e experimental.

---

## 🚀 Objetivos

### Objetivo geral

Desenvolver uma solução de estatística aplicada que permita realizar análises inferenciais, construir modelos preditivos, auditar seus resultados e traduzir os achados para uma linguagem executiva.

### Objetivos específicos

- Aplicar testes de hipóteses em comparações entre grupos.
- Verificar as premissas dos modelos estatísticos.
- Compreender a relação entre testes estatísticos e regressão.
- Construir modelos de regressão linear e logística.
- Avaliar a qualidade dos ajustes.
- Identificar problemas de heterocedasticidade e multicolinearidade.
- Interpretar coeficientes e efeitos marginais.
- Avaliar modelos de classificação binária.
- Simular diferentes limiares de classificação.
- Desenvolver relatórios técnicos e executivos.
- Automatizar análises por meio de uma CLI.
- Desenvolver um dashboard web interativo.
- Promover a rastreabilidade e a governança estatística.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento e processamento estatístico |
| Pandas | Manipulação e preparação de dados |
| NumPy | Computação numérica |
| SciPy | Testes de hipóteses e inferência estatística |
| Statsmodels | Regressão linear, logística e diagnósticos |
| Scikit-learn | Avaliação de modelos preditivos |
| Matplotlib | Visualização de dados |
| Jupyter Notebook | Laboratório estatístico |
| HTML5 | Estrutura do dashboard |
| CSS3 | Estilização e temas visuais |
| JavaScript | Interatividade e simulações |
| PowerShell | Execução da CLI |
| CSV | Importação e exportação de dados |
| Excel | Entrada de bases externas |
| Markdown | Relatórios técnicos e executivos |
| Git e GitHub | Versionamento e documentação |

---

## 🏗️ Arquitetura do Projeto

O projeto evoluiu de um laboratório exploratório para uma solução estruturada de análise estatística e apoio à decisão.

### Visão geral

```mermaid
flowchart TD
    A["Bases de Dados"] --> B["Preparação e Validação"]

    B --> C["Estatística Inferencial"]
    B --> D["Regressão Linear"]
    B --> E["Regressão Logística"]

    C --> F["Testes de Hipóteses"]
    D --> G["Diagnóstico de Resíduos"]
    E --> H["Auditoria de Churn"]

    H --> I["VIF e Colinearidade"]
    H --> J["Odds Ratio e AME"]
    H --> K["ROC-AUC e Brier Score"]

    F --> L["Interpretação Estatística"]
    G --> L
    I --> L
    J --> L
    K --> L

    L --> M["Relatório Executivo"]
    L --> N["CLI Interativa"]
    L --> O["Dashboard Web"]

    M --> P["Apoio à Tomada de Decisão"]
    N --> P
    O --> P
```

### Evolução das camadas

| Camada | Responsabilidade |
|---|---|
| Laboratório estatístico | Exploração e experimentação |
| Inferência estatística | Testes de hipóteses e premissas |
| Modelagem linear | Estimativa de relações contínuas |
| Modelagem logística | Estimativa de probabilidades de churn |
| Auditoria estatística | Validação dos modelos |
| Inteligência de negócios | Tradução dos resultados |
| CLI | Automação e reutilização |
| Dashboard Web | Visualização e simulação |

### Princípios arquiteturais

- Separação de responsabilidades.
- Reprodutibilidade das análises.
- Validação das premissas.
- Rastreabilidade dos resultados.
- Transparência estatística.
- Reutilização de código.
- Evolução incremental.
- Comunicação entre áreas técnicas e de negócio.

---

# 🔬 Jornada do Laboratório

## Fase 1 — Comparação de Grupos e Premissas

**Dataset:** `df_alturas`

### Objetivo

Validar diferenças entre as médias de dois grupos sem assumir automaticamente a homogeneidade das variâncias.

### 1. Verificação de normalidade

Utilização do teste de Shapiro-Wilk para avaliar a compatibilidade dos dados com a hipótese de normalidade.

**Hipóteses:**

- H₀: os dados são compatíveis com uma distribuição normal.
- H₁: os dados não são compatíveis com uma distribuição normal.

```python
from scipy.stats import shapiro

estatistica, p_valor = shapiro(grupo)
```

### 2. Homogeneidade das variâncias

Utilização do teste de Levene para avaliar a igualdade das variâncias entre os grupos.

```python
from scipy.stats import levene

estatistica, p_valor = levene(grupo_a, grupo_b)
```

**Hipóteses:**

- H₀: as variâncias são iguais.
- H₁: as variâncias são diferentes.

### 3. Teste t de Welch

Quando não é adequado assumir variâncias iguais, o teste t de Welch permite comparar as médias ajustando os graus de liberdade.

```python
from scipy.stats import ttest_ind

resultado = ttest_ind(
    grupo_a,
    grupo_b,
    equal_var=False
)
```

### Resultados obtidos

| Indicador | Resultado |
|---|---:|
| p-valor de Welch | `5.95e-13` |
| Cohen's d | `-1.09` |
| Significância estatística | Sim, ao nível de 5% |
| Magnitude do efeito | Grande, pela convenção usual |

### Interpretação

O resultado apresenta forte evidência contra a hipótese de igualdade das médias.

O tamanho de efeito de Cohen indica uma diferença de magnitude relevante na escala padronizada.

O sinal negativo depende da ordem de subtração dos grupos.

### 4. Ponte entre comparação de grupos e regressão

A comparação entre duas médias pode ser representada por uma regressão linear com variável indicadora.

$$
Y_i = \beta_0 + \beta_1 Treatment_i + \varepsilon_i
$$

Onde:

- `β₀`: média do grupo de referência.
- `β₁`: diferença média entre os grupos.
- `Treatment`: variável indicadora do grupo.
- `ε`: termo de erro.

```python
import statsmodels.formula.api as smf

modelo = smf.ols(
    "altura ~ C(Treatment)",
    data=df_alturas
).fit()
```

### 5. Erros-padrão robustos HC3

A aplicação de erros-padrão robustos permite recalcular a inferência sem alterar os coeficientes estimados pelo OLS.

```python
modelo_hc3 = modelo.get_robustcov_results(
    cov_type="HC3"
)
```

Benefícios:

- Maior robustez à heterocedasticidade.
- Reavaliação dos erros-padrão.
- Recalibração das estatísticas de teste.
- Intervalos de confiança robustos.

> O HC3 não corrige automaticamente problemas de especificação do modelo nem substitui a investigação das premissas.

### Fluxo da análise

```mermaid
flowchart TD
    A["Comparação de Grupos"] --> B["Análise Descritiva"]
    B --> C["Teste de Normalidade"]
    C --> D["Teste de Levene"]
    D --> E["Teste t de Welch"]
    E --> F["Tamanho de Efeito"]
    F --> G["Regressão OLS"]
    G --> H["Erros-padrão HC3"]
    H --> I["Interpretação"]
```

---

## Fase 2 — Regressão Linear Simples

**Dataset:** `df_dsa`

### Objetivo

Modelar uma relação entre variáveis contínuas utilizando regressão linear simples, diagnosticar os resíduos e traduzir os resultados para uma leitura executiva.

### Modelo estatístico

$$
Y_i = \beta_0 + \beta_1 X_i + \varepsilon_i
$$

Onde:

| Termo | Significado |
|---|---|
| `Y` | Variável dependente |
| `X` | Variável explicativa |
| `β₀` | Intercepto |
| `β₁` | Coeficiente angular |
| `ε` | Erro aleatório |

### Ajuste do modelo OLS

OLS — Ordinary Least Squares.

O método estima os coeficientes minimizando a soma dos quadrados dos resíduos.

$$
\min \sum_{i=1}^{n}(y_i-\hat{y}_i)^2
$$

### Resultados obtidos

| Métrica | Resultado |
|---|---:|
| Observações | 50 |
| R² | 0.884 |
| Durbin-Watson | 2.127 |
| Breusch-Pagan (p-valor) | 0.1518 |

### 1. Coeficiente de determinação — R²

$$
R^2 = 1-\frac{SS_{res}}{SS_{tot}}
$$

<pre>
R² = 0.884

██████████████████░░ 88,4%
</pre>

O modelo explica aproximadamente 88,4% da variabilidade observada na variável dependente, dentro da amostra analisada.

Esse resultado não garante o mesmo desempenho em novos dados.

### 2. Teste de Durbin-Watson

Resultado:

```text
Durbin-Watson = 2.127
```

O valor próximo de 2 não sugere autocorrelação serial de primeira ordem relevante, considerando a ordenação utilizada.

A interpretação depende de existir uma ordem significativa nas observações.

### 3. Teste de Breusch-Pagan

Resultado:

```text
p-valor = 0.1518
```

Ao nível de significância de 5%, não há evidência suficiente para rejeitar a hipótese de homocedasticidade no teste aplicado.

Isso não comprova que a variância dos erros seja constante.

### 4. Diagnóstico de resíduos

A auditoria do modelo contempla a investigação de:

- Linearidade.
- Distribuição dos resíduos.
- Homogeneidade da variância.
- Autocorrelação.
- Observações influentes.
- Possíveis valores discrepantes.

### 5. Comunicação executiva

A interpretação dos resultados deve priorizar:

- Significado dos coeficientes.
- Magnitude dos efeitos.
- Qualidade do ajuste.
- Limitações do modelo.
- Aplicabilidade dos resultados.

> Um modelo com R² elevado não é necessariamente um modelo adequado para previsão ou para inferência causal.

---

## Fase 3 — Regressão Logística e Auditoria de Churn

**Dataset:** `df_churn`

**Estudo de caso:** Connecta Telecom

### Objetivo

Estimar a probabilidade de cancelamento de clientes utilizando regressão logística binária.

### Variável-alvo

| Valor | Significado |
|---:|---|
| `0` | Cliente permanece |
| `1` | Cliente cancela |

### Características da base

| Indicador | Valor |
|---|---:|
| Tipo de base | Sintética |
| Quantidade de clientes | 2.000 |
| Taxa de churn | 34,95% |
| Clientes com churn | 699 |
| Clientes sem churn | 1.301 |

### Modelo logístico

A regressão logística utiliza a função logística para estimar probabilidades entre zero e um.

$$
P(Y=1|X)=
\frac{1}{1+e^{-z}}
$$

Onde:

$$
z=\beta_0+\beta_1X_1+\cdots+\beta_kX_k
$$

### Ajuste com Statsmodels

```python
import statsmodels.formula.api as smf

modelo = smf.logit(
    formula=formula,
    data=df_churn
).fit()
```

### 1. Categorias de referência — Treatment

A definição explícita das categorias de referência permite interpretar corretamente os coeficientes.

```python
C(Tipo_Contrato, Treatment(reference="Dois anos"))
```

Essa abordagem evita ambiguidades na interpretação dos contrastes entre categorias.

### 2. Odds Ratio — OR

O Odds Ratio representa a razão de chances associada a uma alteração na variável explicativa, mantendo as demais variáveis constantes.

$$
OR=e^{\beta}
$$

```python
import numpy as np

odds_ratio = np.exp(modelo.params)
```

### Resultado de destaque

| Variável | Odds Ratio |
|---|---:|
| Contrato Mensal | 82.41 |

Um OR elevado não significa que a probabilidade de cancelamento seja multiplicada pelo mesmo valor.

Sua interpretação depende da categoria de referência, das demais variáveis e da especificação do modelo.

### 3. Efeitos Marginais Médios — AME

O AME — Average Marginal Effect — permite traduzir os resultados para uma escala mais próxima da linguagem de negócio.

```python
efeitos = modelo.get_margeff(
    at="overall",
    dummy=True
)

print(efeitos.summary())
```

### Exemplo de interpretação

```text
AME = +0.5874
```

Equivalente a uma diferença média estimada de:

**+58,74 pontos percentuais.**

Para variáveis categóricas, a interpretação deve considerar o contraste com a categoria de referência.

| Métrica | Interpretação |
|---|---|
| Coeficiente | Alteração no logaritmo das chances |
| Odds Ratio | Razão de chances |
| AME | Efeito médio na escala de probabilidade |

### 4. Auditoria de multicolinearidade — VIF

O Variance Inflation Factor avalia a inflação da variância dos coeficientes associada à dependência linear entre preditores.

$$
VIF_j=\frac{1}{1-R_j^2}
$$

### Resultados observados

| Variável | VIF |
|---|---:|
| `Fatura_Mensal` | 13.167 |
| `Tipo_Contrato[T.Dois anos]` | 6.064 |

### Referência interpretativa

| VIF | Interpretação indicativa |
|---|---|
| Próximo de 1 | Baixa colinearidade |
| Entre 1 e 5 | Investigar conforme o contexto |
| Entre 5 e 10 | Atenção à estabilidade |
| Acima de 10 | Colinearidade elevada |

Esses limites são heurísticos, não regras universais.

### Cuidados de governança

A colinearidade pode comprometer a estabilidade dos coeficientes e dificultar a interpretação individual dos efeitos.

O VIF deve ser calculado sobre a matriz de preditores efetivamente utilizada pelo modelo.

```python
from statsmodels.stats.outliers_influence import (
    variance_inflation_factor
)
```

### 5. Discriminação — ROC-AUC

A ROC-AUC avalia a capacidade do modelo de ordenar clientes conforme o risco de cancelamento.

```text
ROC-AUC = 0.8794
```

| ROC-AUC | Interpretação geral |
|---|---|
| 0.50 | Discriminação equivalente ao acaso |
| 0.60–0.70 | Discriminação limitada |
| 0.70–0.80 | Discriminação razoável |
| 0.80–0.90 | Boa discriminação |
| 0.90–1.00 | Discriminação muito elevada |

As faixas são referências didáticas e dependem do domínio.

### 6. Avaliação probabilística — Brier Score

O Brier Score mede o erro quadrático médio das probabilidades previstas.

$$
BS=\frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)^2
$$

Onde:

- `pᵢ`: probabilidade prevista.
- `yᵢ`: resultado observado.
- `n`: quantidade de observações.

```text
Brier Score = 0.1344
```

Quanto menor o valor, melhor o desempenho probabilístico, considerando a mesma base de avaliação.

O Brier Score combina aspectos de calibração e capacidade discriminativa. Sua interpretação deve ser complementada por curvas de calibração e comparação com um modelo de referência.

### 7. Threshold de classificação

O threshold define o limite utilizado para transformar uma probabilidade em uma classe prevista.

```python
y_pred = (probabilidades >= 0.5).astype(int)
```

### Resultados com threshold de 0.5

| Métrica | Resultado |
|---|---:|
| Accuracy | 80% |
| Recall de churn | 70% |
| Churn não identificado | 30% |

### Interpretação de negócio

Embora o modelo apresente boa capacidade de discriminação, aproximadamente 30% dos clientes que efetivamente cancelaram não foram identificados nesse limiar, conforme os resultados do experimento.

A escolha do threshold deve considerar:

- Custo de perder um cliente.
- Custo de uma campanha de retenção.
- Capacidade operacional da equipe.
- Custo dos falsos positivos.
- Custo dos falsos negativos.

### Pipeline de auditoria

```mermaid
flowchart TD
    A["Base de Clientes"] --> B["Preparação dos Dados"]
    B --> C["Definição das Referências"]
    C --> D["Regressão Logística"]

    D --> E["Coeficientes"]
    D --> F["Probabilidades"]

    E --> G["Odds Ratio"]
    E --> H["AME"]
    E --> I["VIF"]

    F --> J["ROC-AUC"]
    F --> K["Brier Score"]
    F --> L["Threshold"]

    L --> M["Matriz de Confusão"]
    M --> N["Accuracy e Recall"]

    G --> O["Relatório Executivo"]
    H --> O
    I --> O
    J --> O
    K --> O
    N --> O
```

---

## Fase 4 — Relatório Executivo para Diretoria

### Objetivo

Transformar métricas estatísticas em informações estratégicas, sem esconder as limitações dos modelos.

### Tradução de resultados técnicos

| Indicador técnico | Tradução para o negócio |
|---|---|
| Odds Ratio | Razão de chances de cancelamento |
| AME | Diferença média estimada de probabilidade |
| ROC-AUC | Capacidade de priorizar clientes de risco |
| Brier Score | Qualidade das probabilidades previstas |
| Recall | Parcela dos cancelamentos identificados |
| VIF | Alerta de instabilidade entre preditores |
| Threshold | Critério operacional de classificação |

### Principais fatores analisados

- Tipo de contrato.
- Serviço de internet.
- Tempo de fidelidade.
- Valor da fatura mensal.

### Plano de ação proposto

#### 1. Retenção de clientes

- Avaliar incentivos para migração de contratos.
- Priorizar clientes com maior risco estimado.
- Monitorar a efetividade das campanhas.

#### 2. Serviço de internet

- Investigar a qualidade percebida do serviço.
- Avaliar a relação entre preço e satisfação.
- Investigar diferenças entre categorias de serviço.

#### 3. Onboarding

- Fortalecer o acompanhamento nos primeiros meses.
- Identificar dificuldades de adaptação.
- Melhorar a comunicação com novos clientes.

#### 4. Governança comercial

- Evitar alterações bruscas de preços sem investigação adicional.
- Avaliar a sensibilidade dos resultados à especificação do modelo.
- Realizar experimentos controlados antes de decisões de grande impacto.

#### 5. Régua de risco

- Simular diferentes thresholds.
- Avaliar falsos positivos e falsos negativos.
- Ajustar a estratégia à capacidade operacional.

### Matriz de recomendações

| Área | Ação proposta | Indicador de acompanhamento |
|---|---|---|
| Comercial | Migração de contratos | Taxa de adesão |
| Retenção | Campanhas direcionadas | Churn pós-campanha |
| Atendimento | Melhorar onboarding | Churn inicial |
| Operações | Investigar qualidade | Reclamações e cancelamentos |
| Financeiro | Avaliar política de preços | Receita e margem |
| Dados | Revisar o modelo | AUC e calibração |

> As recomendações representam hipóteses de negócio a serem validadas. Associação estatística não estabelece causalidade.

---

## Fase 5 — CLI Interativa no PowerShell

**Arquivo:** `churn_cli.py`

### Objetivo

Empacotar o motor estatístico em uma ferramenta reutilizável de linha de comando.

### Funcionalidades

- Menu interativo.
- Execução do pipeline Connecta Telecom.
- Importação de bases externas.
- Leitura de arquivos CSV.
- Leitura de arquivos Excel.
- Validação do alvo binário.
- Seleção de variáveis explicativas.
- Construção da fórmula estatística.
- Ajuste do modelo.
- Avaliação das métricas.
- Exportação de relatórios.

### Execução

```powershell
python churn_cli.py
```

### Menu interativo

```text
=========================================
       LABORATÓRIO DE CHURN
=========================================

[1] Connecta Telecom
[2] Analisar arquivo externo
[0] Sair

=========================================
```

### Opção 1 — Connecta Telecom

Executa o pipeline estatístico padrão.

Etapas:

1. Carregamento da base.
2. Validação dos dados.
3. Definição das categorias de referência.
4. Ajuste da regressão logística.
5. Análise de Odds Ratio.
6. Cálculo de AME.
7. Auditoria de VIF.
8. Avaliação preditiva.
9. Geração do relatório técnico em Markdown.

### Opção 2 — Arquivos externos

Permite utilizar bases próprias nos formatos:

```text
.csv
.xlsx
```

A ferramenta valida a variável-alvo e permite selecionar as variáveis explicativas.

### Testes realizados

#### Base 1 — Clientes Churn Teste

**Arquivo:** `clientes_churn_teste.csv`

| Indicador | Resultado |
|---|---:|
| Observações | 800 |
| Variável explicativa | Tipo_Plano |
| ROC-AUC | 0.7350 |
| Brier Score | 0.1944 |
| VIF | 1.301 |

#### Base 2 — Clientes Churn 1800

**Arquivo:** `clientes_churn_1800.csv`

| Indicador | Resultado |
|---|---:|
| Observações | 1.800 |
| Taxa de churn | 49,67% |
| Variável utilizada | Servico_Internet |
| ROC-AUC | 0.5980 |
| Brier Score | 0.2409 |

### Aprendizado sobre variáveis omitidas

A utilização de apenas uma variável explicativa pode limitar a capacidade preditiva do modelo.

Variáveis adicionais relevantes para investigação:

- `Fidelidade_Meses`
- `Tipo_Contrato`
- `Fatura_Mensal`

Um desempenho inferior não implica necessariamente falha do algoritmo.

É necessário investigar a qualidade dos dados, a seleção das variáveis e a especificação do modelo.

### Fluxo da CLI

```mermaid
flowchart TD
    A["Iniciar CLI"] --> B{"Selecionar opção"}

    B -->|1| C["Connecta Telecom"]
    B -->|2| D["Arquivo Externo"]
    B -->|0| E["Encerrar"]

    D --> F["Validar CSV ou XLSX"]
    F --> G["Selecionar Variáveis"]

    C --> H["Ajustar Logit"]
    G --> H

    H --> I["Auditar Modelo"]
    I --> J["Calcular Métricas"]
    J --> K["Gerar Relatório Markdown"]
```

---

## Fase 6 — Dashboard Web Interativo

**Arquivo:** `connecta_churn_dashboard.html`

### Objetivo

Disponibilizar uma interface visual para exploração de dados, simulação de thresholds e comunicação executiva.

### Características

- Arquivo HTML único.
- Interface interativa.
- Processamento local no navegador.
- Tema claro e escuro.
- Importação local de CSV.
- Visualização de indicadores.
- Simulação de limiar de classificação.
- Tabela de resultados técnicos.
- Memorando executivo dinâmico.

### Funcionalidades

#### Seletor de cenários

Permite alternar entre os cenários disponíveis para análise.

#### Importação de dados

Carregamento de arquivos CSV diretamente pelo navegador.

#### Dashboard de indicadores

- Taxa de churn.
- Distribuição por categoria.
- Indicadores de risco.
- Métricas de classificação.
- Comparação com a média global.

#### Simulador de threshold

Permite avaliar o impacto de diferentes limites de classificação.

```javascript
const classePrevista =
    probabilidade >= threshold ? 1 : 0;
```

#### Memorando executivo

Geração de um documento dinâmico com:

- Resumo dos resultados.
- Principais indicadores.
- Recomendações.
- Limitações da análise.
- Plano de ação.

Recursos disponíveis:

- Cópia em Markdown.
- Impressão.
- Salvamento em PDF pelo navegador.

### Fluxo de utilização

```mermaid
flowchart LR
    A["Selecionar Cenário"] --> B["Carregar Dados"]
    B --> C["Visualizar Indicadores"]
    C --> D["Simular Threshold"]
    D --> E["Avaliar Resultados"]
    E --> F["Memorando Executivo"]
    F --> G["Markdown ou PDF"]
```

### Exemplo de análise descritiva

Na base `clientes_churn_1800.csv`:

| Indicador | Resultado |
|---|---:|
| Churn global | 49,67% |
| Churn — Fibra Óptica | 57,91% |
| Diferença | +8,24 p.p. |

### Interpretação

O grupo de clientes de Fibra Óptica apresenta uma taxa observada de cancelamento superior à média global da base.

Entretanto, essa diferença descritiva não representa necessariamente o efeito isolado do tipo de serviço.

Outras características dos clientes podem explicar parte da diferença.

### Análise descritiva versus multivariada

| Análise descritiva | Análise multivariada |
|---|---|
| Compara taxas observadas | Controla outras variáveis |
| Utiliza agrupamentos | Utiliza modelos estatísticos |
| Identifica padrões | Estima associações condicionais |
| Não controla confundidores | Pode controlar confundidores observados |
| Dashboard | Regressão logística na CLI |

---

# 📊 Resultados Estatísticos

## Resumo dos experimentos

| Experimento | Métrica | Resultado |
|---|---|---:|
| Comparação de grupos | Welch p-valor | 5.95e-13 |
| Comparação de grupos | Cohen's d | -1.09 |
| Regressão linear | R² | 0.884 |
| Regressão linear | Durbin-Watson | 2.127 |
| Regressão linear | Breusch-Pagan | 0.1518 |
| Connecta Telecom | ROC-AUC | 0.8794 |
| Connecta Telecom | Brier Score | 0.1344 |
| Connecta Telecom | Accuracy | 80% |
| Connecta Telecom | Recall | 70% |
| Clientes 800 | ROC-AUC | 0.7350 |
| Clientes 800 | Brier Score | 0.1944 |
| Clientes 1800 | ROC-AUC | 0.5980 |
| Clientes 1800 | Brier Score | 0.2409 |

## Comparação dos modelos de churn

| Base | Observações | ROC-AUC | Brier Score |
|---|---:|---:|---:|
| Connecta Telecom | 2.000 | 0.8794 | 0.1344 |
| Clientes 800 | 800 | 0.7350 | 0.1944 |
| Clientes 1800 | 1.800 | 0.5980 | 0.2409 |

> Os resultados pertencem a bases e especificações diferentes. A comparação é descritiva e não constitui um benchmark controlado entre modelos.

## Métricas de classificação

| Métrica | Finalidade |
|---|---|
| Accuracy | Proporção total de classificações corretas |
| Precision | Proporção de positivos previstos que são verdadeiros |
| Recall | Proporção dos positivos reais identificados |
| F1-Score | Média harmônica entre precision e recall |
| ROC-AUC | Capacidade de discriminação |
| Brier Score | Erro das probabilidades previstas |
| Threshold | Limiar de classificação |

## Matriz de confusão

```mermaid
flowchart TD
    A["Resultado Real"] --> B["Churn"]
    A --> C["Não Churn"]

    B --> D["Previsto Churn: TP"]
    B --> E["Previsto Não Churn: FN"]

    C --> F["Previsto Churn: FP"]
    C --> G["Previsto Não Churn: TN"]
```

| | Previsto Churn | Previsto Não Churn |
|---|---|---|
| Churn real | Verdadeiro Positivo | Falso Negativo |
| Não churn real | Falso Positivo | Verdadeiro Negativo |

### Fórmulas

**Accuracy**

$$
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
$$

**Precision**

$$
Precision=\frac{TP}{TP+FP}
$$

**Recall**

$$
Recall=\frac{TP}{TP+FN}
$$

**F1-Score**

$$
F1=2\frac{Precision\cdot Recall}{Precision+Recall}
$$

---

# 🛡️ Governança e Boas Práticas

## 1. Descritivo não é multivariado

Uma diferença entre taxas observadas não representa automaticamente o efeito isolado de uma variável.

## 2. Correlação não implica causalidade

Os modelos identificam associações estatísticas que precisam ser investigadas antes de serem interpretadas como relações causais.

## 3. Odds Ratio não é probabilidade

Um OR elevado não significa um aumento proporcional da probabilidade de ocorrência do evento.

A interpretação deve considerar os efeitos marginais e a categoria de referência.

## 4. VIF exige atenção

A multicolinearidade pode comprometer a estabilidade dos coeficientes e a interpretação individual das variáveis.

## 5. AME exige contexto

Os efeitos marginais devem ser interpretados considerando:

- Escala da variável.
- Categoria de referência.
- Distribuição dos dados.
- Especificação do modelo.
- Incerteza estatística.

## 6. Threshold é uma decisão de negócio

O limiar de 0.5 não é necessariamente o melhor para todos os cenários.

A escolha deve considerar o custo dos erros e a capacidade de atuação da empresa.

## 7. Especificação antes da decisão

Um modelo com baixa capacidade preditiva pode estar limitado por:

- Variáveis relevantes omitidas.
- Dados de baixa qualidade.
- Relações não lineares.
- Categorias mal representadas.
- Problemas de amostragem.
- Especificação inadequada.

## 8. Avaliação fora da amostra

O desempenho obtido na base de treinamento pode ser otimista.

A validação em dados não utilizados no ajuste é fundamental para avaliar a capacidade de generalização.

## 9. Calibração e discriminação são diferentes

Um modelo pode ordenar corretamente os clientes por risco e ainda produzir probabilidades mal calibradas.

Por isso, ROC-AUC e Brier Score devem ser analisados em conjunto com outras verificações.

## 10. Transparência estatística

Os relatórios devem apresentar:

- Fonte dos dados.
- Tamanho da amostra.
- Variáveis utilizadas.
- Categorias de referência.
- Premissas.
- Métricas.
- Limitações.
- Recomendações.

---

# 📦 Instalação e Execução

## Pré-requisitos

- Python 3.
- Jupyter Notebook ou JupyterLab.
- PowerShell ou terminal.
- Navegador web moderno.

## 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

## 2. Acessar o diretório

```bash
cd nome-do-repositorio
```

## 3. Criar ambiente virtual

```powershell
python -m venv .venv
```

## 4. Ativar o ambiente virtual

### PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### CMD

```cmd
.venv\Scripts\activate.bat
```

## 5. Instalar as dependências

```powershell
pip install pandas numpy scipy statsmodels scikit-learn matplotlib openpyxl jupyterlab
```

## 6. Executar o laboratório

```powershell
jupyter lab
```

Abra o notebook correspondente ao laboratório estatístico.

## 7. Executar a CLI

```powershell
python churn_cli.py
```

## 8. Executar o dashboard

Abra diretamente no navegador:

```text
connecta_churn_dashboard.html
```

Caso o dashboard utilize bibliotecas externas por CDN, será necessária conexão com a internet para carregar esses recursos. Para uso totalmente offline, as dependências devem estar disponíveis localmente.

---

# 📂 Estrutura do Repositório

Estrutura sugerida para organização e evolução do projeto:

```text
.
├── README.md
├── requirements.txt
├── churn_cli.py
├── connecta_churn_dashboard.html
│
├── notebooks/
│   └── laboratorio_estatistica.ipynb
│
├── dados/
│   ├── clientes_churn_teste.csv
│   └── clientes_churn_1800.csv
│
├── relatorios/
│   ├── relatorio_tecnico.md
│   └── relatorio_executivo.md
│
├── imagens/
│   ├── dashboard.png
│   └── graficos/
│
└── testes/
    └── test_churn.py
```

## Descrição dos componentes

| Componente | Responsabilidade |
|---|---|
| `churn_cli.py` | Motor de análise via terminal |
| `connecta_churn_dashboard.html` | Interface visual |
| `notebooks/` | Laboratórios estatísticos |
| `dados/` | Bases de experimentação |
| `relatorios/` | Documentação dos resultados |
| `imagens/` | Gráficos e capturas de tela |
| `testes/` | Testes automatizados |
| `requirements.txt` | Dependências Python |

---

# 🧪 Testes e Validação

## Cenário 1 — Comparação de grupos

Validar:

- Normalidade.
- Homogeneidade das variâncias.
- Teste de Welch.
- Tamanho de efeito.
- Regressão com variável indicadora.

## Cenário 2 — Regressão linear

Validar:

- Coeficientes.
- R².
- Resíduos.
- Heterocedasticidade.
- Autocorrelação.
- Observações influentes.

## Cenário 3 — Regressão logística

Validar:

- Alvo binário.
- Categorias de referência.
- Convergência do modelo.
- Odds Ratio.
- AME.
- VIF.
- ROC-AUC.
- Brier Score.

## Cenário 4 — Arquivos externos

Validar:

- Arquivo CSV.
- Arquivo XLSX.
- Colunas ausentes.
- Valores nulos.
- Tipos incompatíveis.
- Alvo diferente de 0 e 1.
- Categorias inválidas.

## Cenário 5 — Simulação de threshold

Comparar diferentes limiares de classificação.

| Threshold | Comportamento esperado |
|---:|---|
| 0.20 | Maior sensibilidade |
| 0.30 | Priorização de mais clientes |
| 0.50 | Limiar convencional |
| 0.70 | Classificação mais restritiva |
| 0.90 | Apenas riscos muito elevados |

A alteração do threshold modifica a classificação, mas não as probabilidades produzidas pelo modelo.

## Cenário 6 — Consistência entre interfaces

Validar:

- Mesma base de entrada.
- Mesma definição do alvo.
- Mesmas regras de classificação.
- Mesmas categorias de referência, quando aplicável.
- Mesmos cálculos para entradas equivalentes.

---

# 🗺️ Roadmap

## Etapa 1 — Estatística Inferencial

- [x] Comparação de grupos.
- [x] Teste de normalidade.
- [x] Teste de Levene.
- [x] Teste t de Welch.
- [x] Tamanho de efeito.
- [x] Regressão com variável indicadora.
- [x] Erros-padrão robustos HC3.

## Etapa 2 — Regressão Linear

- [x] Ajuste OLS.
- [x] Coeficiente de determinação.
- [x] Diagnóstico de resíduos.
- [x] Durbin-Watson.
- [x] Breusch-Pagan.
- [x] Relatório executivo.

## Etapa 3 — Regressão Logística

- [x] Modelagem binária.
- [x] Categorias de referência.
- [x] Odds Ratio.
- [x] Efeitos marginais médios.
- [x] Auditoria de VIF.
- [x] ROC-AUC.
- [x] Brier Score.
- [x] Accuracy.
- [x] Recall.
- [x] Análise de threshold.

## Etapa 4 — Inteligência de Negócios

- [x] Relatório executivo.
- [x] Tradução de métricas estatísticas.
- [x] Plano de ação.
- [x] Recomendações por área.
- [x] Governança estatística.

## Etapa 5 — Engenharia de Ferramentas

- [x] CLI interativa.
- [x] Importação de CSV.
- [x] Importação de Excel.
- [x] Validação de alvo binário.
- [x] Exportação Markdown.
- [x] Dashboard Web.
- [x] Simulação de threshold.
- [x] Memorando executivo.
- [x] Tema claro e escuro.

## Etapa 6 — Evolução Futura

- [ ] Implementar validação cruzada estratificada.
- [ ] Separar conjuntos de treinamento e teste.
- [ ] Implementar curvas de calibração.
- [ ] Implementar curvas Precision-Recall.
- [ ] Implementar otimização de threshold por custo.
- [ ] Implementar intervalos de confiança por bootstrap.
- [ ] Comparar regressão logística com outros classificadores.
- [ ] Implementar regularização L1 e L2.
- [ ] Implementar testes automatizados com Pytest.
- [ ] Integrar os resultados ao Power BI.
- [ ] Integrar banco de dados relacional.
- [ ] Implementar versionamento dos modelos.
- [ ] Criar manifesto de execução.
- [ ] Adicionar capturas de tela.
- [ ] Implementar monitoramento de desempenho.

---

# 🎓 Competências Desenvolvidas

## Estatística Aplicada

- Estatística descritiva.
- Estatística inferencial.
- Testes de hipóteses.
- Valor-p.
- Intervalos de confiança.
- Tamanho de efeito.
- Normalidade.
- Homocedasticidade.
- Heterocedasticidade.
- Multicolinearidade.
- Diagnóstico de resíduos.

## Modelagem Estatística

- Regressão linear.
- Regressão logística.
- Ordinary Least Squares.
- Variáveis indicadoras.
- Categorias de referência.
- Odds Ratio.
- Efeitos marginais.
- Erros-padrão robustos.
- Avaliação de modelos.

## Machine Learning

- Classificação binária.
- Estimativa de probabilidades.
- ROC-AUC.
- Brier Score.
- Matriz de confusão.
- Accuracy.
- Precision.
- Recall.
- Threshold de classificação.
- Avaliação de desempenho.

## Análise de Dados

- Manipulação de DataFrames.
- Preparação de dados.
- Validação de esquemas.
- Análise exploratória.
- Agrupamentos.
- Análise de categorias.
- Visualização de indicadores.
- Interpretação de resultados.

## Engenharia de Software

- Desenvolvimento em Python.
- Modularização.
- Reutilização de código.
- Separação de responsabilidades.
- Desenvolvimento de CLI.
- Validação de entradas.
- Tratamento de exceções.
- Automação de processos.
- Versionamento.

## Desenvolvimento Web

- HTML5.
- CSS3.
- JavaScript.
- Dashboards interativos.
- Manipulação local de dados.
- Simulação de cenários.
- Geração de relatórios.

## Business Intelligence

- Análise de churn.
- Gestão de risco comercial.
- Retenção de clientes.
- Indicadores de desempenho.
- Priorização de oportunidades.
- Comunicação executiva.
- Apoio à tomada de decisão.

## Governança de Modelos

- Transparência estatística.
- Auditoria de premissas.
- Rastreabilidade.
- Interpretação de coeficientes.
- Identificação de limitações.
- Validação de modelos.
- Uso responsável de resultados preditivos.

---

# 📸 Capturas de Tela

Seção reservada para futuras imagens demonstrativas.

- Laboratório Jupyter.
- Comparação de grupos.
- Diagnóstico de resíduos.
- Resultados da regressão logística.
- Auditoria de VIF.
- Dashboard no tema claro.
- Dashboard no tema escuro.
- Simulador de threshold.
- Memorando executivo.
- CLI no PowerShell.

---

# 📌 Considerações Finais

O Laboratório de Estatística Aplicada em Python demonstra a evolução de conceitos estatísticos fundamentais para uma solução prática de modelagem, auditoria e apoio à tomada de decisão.

O projeto conecta a estatística inferencial à análise preditiva, explorando não apenas a construção de modelos, mas também a avaliação de suas premissas, limitações e capacidade de interpretação.

A evolução do laboratório para uma CLI e um dashboard web demonstra a transformação do conhecimento estatístico em ferramentas reutilizáveis.

O principal diferencial do projeto é a preocupação com a governança dos resultados.

Um modelo estatístico não deve ser avaliado exclusivamente pela sua capacidade de produzir números ou classificações. É necessário compreender o significado desses resultados, suas limitações e os riscos envolvidos em sua utilização.

**O objetivo não é apenas prever, mas compreender, auditar e transformar resultados estatísticos em decisões fundamentadas.**

---

# 🤝 Contribuições

Sugestões e melhorias são bem-vindas.

1. Faça um Fork do projeto.
2. Crie uma branch.
3. Implemente suas melhorias.
4. Realize um commit.
5. Envie um Pull Request.

---

# 📄 Licença

A licença do projeto será definida em uma próxima atualização.

---

<div align="center">

## 📊 Laboratório de Estatística Aplicada em Python

**Estatística • Python • Machine Learning • Data Analytics**

**Business Intelligence • Modelagem Preditiva • Governança de Dados**

Projeto desenvolvido para aprendizagem, experimentação e evolução profissional.

**Pra cima e avante! 🚀**

</div>
