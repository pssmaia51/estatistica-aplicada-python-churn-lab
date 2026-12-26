# Relatório Técnico — Connecta Telecom

- **Registros:** 2000
- **Taxa de Churn:** 34.95%
- **Pseudo R²:** 0.3681 | **ROC-AUC:** 0.8794 | **Brier Score:** 0.1344

## VIF (Colinearidade)
```
                                             Variável    VIF  Status
    C(Tipo_Contrato, Treatment('Anual'))[T.Dois anos]  6.064 ⚠️ ALTO
       C(Tipo_Contrato, Treatment('Anual'))[T.Mensal]  4.379      OK
         C(Servico_Internet, Treatment('Não'))[T.DSL]  3.064      OK
C(Servico_Internet, Treatment('Não'))[T.Fibra Óptica]  3.063      OK
                                     Fidelidade_Meses  1.704      OK
                                        Fatura_Mensal 13.167 ⚠️ ALTO
```

## Odds Ratio
```
                                                         beta       OR  IC_95_inf  IC_95_sup  p_valor
Intercept                                             -4.7245   0.0089     0.0020     0.0394   0.0000
C(Tipo_Contrato, Treatment('Anual'))[T.Dois anos]     -1.1182   0.3269     0.1188     0.8991   0.0303
C(Tipo_Contrato, Treatment('Anual'))[T.Mensal]         4.4118  82.4139    42.9053   158.3032   0.0000
C(Servico_Internet, Treatment('Não'))[T.DSL]          -0.0042   0.9958     0.6265     1.5827   0.9858
C(Servico_Internet, Treatment('Não'))[T.Fibra Óptica]  1.4149   4.1160     2.6331     6.4342   0.0000
Fidelidade_Meses                                      -0.0505   0.9508     0.9431     0.9586   0.0000
Fatura_Mensal                                          0.0349   1.0355     1.0112     1.0605   0.0041
```

## Efeitos Marginais Médios (AME)
```
        Logit Marginal Effects       
=====================================
Dep. Variable:                  Churn
Method:                          dydx
At:                           overall
=========================================================================================================================
                                                           dy/dx    std err          z      P>|z|      [0.025      0.975]
-------------------------------------------------------------------------------------------------------------------------
C(Tipo_Contrato, Treatment('Anual'))[T.Dois anos]        -0.1489      0.068     -2.176      0.030      -0.283      -0.015
C(Tipo_Contrato, Treatment('Anual'))[T.Mensal]            0.5874      0.037     15.955      0.000       0.515       0.660
C(Servico_Internet, Treatment('Não'))[T.DSL]             -0.0006      0.031     -0.018      0.986      -0.062       0.061
C(Servico_Internet, Treatment('Não'))[T.Fibra Óptica]     0.1884      0.029      6.467      0.000       0.131       0.245
Fidelidade_Meses                                         -0.0067      0.000    -14.450      0.000      -0.008      -0.006
Fatura_Mensal                                             0.0046      0.002      2.898      0.004       0.002       0.008
=========================================================================================================================
```
