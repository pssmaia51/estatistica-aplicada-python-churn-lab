# Relatório Técnico — Nova Analise Churn

- **Registros:** 800
- **Taxa de Churn:** 42.38%
- **Pseudo R²:** 0.1644 | **ROC-AUC:** 0.7350 | **Brier Score:** 0.1944

## VIF (Colinearidade)
```
               Variável   VIF Status
C(Tipo_Plano)[T.Bienal] 1.301     OK
C(Tipo_Plano)[T.Mensal] 1.301     OK
```

## Odds Ratio
```
                           beta      OR  IC_95_inf  IC_95_sup  p_valor
Intercept               -1.1945  0.3029     0.2227     0.4118   0.0000
C(Tipo_Plano)[T.Bienal] -1.3357  0.2630     0.1248     0.5540   0.0004
C(Tipo_Plano)[T.Mensal]  1.6652  5.2868     3.6839     7.5873   0.0000
```

## Efeitos Marginais Médios (AME)
```
        Logit Marginal Effects       
=====================================
Dep. Variable:                  Churn
Method:                          dydx
At:                           overall
===========================================================================================
                             dy/dx    std err          z      P>|z|      [0.025      0.975]
-------------------------------------------------------------------------------------------
C(Tipo_Plano)[T.Bienal]    -0.2596      0.073     -3.559      0.000      -0.403      -0.117
C(Tipo_Plano)[T.Mensal]     0.3237      0.028     11.703      0.000       0.269       0.378
===========================================================================================
```
