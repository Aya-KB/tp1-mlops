import numpy as np
import pandas as pd
import shap

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt

from xai_commun import m, Xte

# S?lectionner 400 transactions
Xs = Xte.sample(400, random_state=0)

# Calculer les valeurs SHAP : classe 1 = fraude
sv = shap.TreeExplainer(m)(Xs)[:, :, 1]

# Importance globale des variables
imp = pd.Series(
    np.abs(sv.values).mean(0),
    index=Xs.columns
)

print(imp.sort_values(ascending=False).round(4).to_string())

# Graphique SHAP Beeswarm
shap.plots.beeswarm(sv, show=False)

plt.tight_layout()
plt.savefig('reports/shap_global.png', dpi=120)
plt.close('all')

# Relation entre montant et contribution SHAP
plt.figure(figsize=(8, 5))

plt.scatter(
    Xs['montant'],
    sv[:, 'montant'].values,
    c=Xs['nuit'],
    cmap='coolwarm',
    s=12
)

plt.xscale('log')
plt.xlabel('montant (MAD)')
plt.ylabel('contribution SHAP du montant')
plt.colorbar(label='nuit')

plt.tight_layout()
plt.savefig('reports/shap_montant.png', dpi=120)
plt.close()

print('Graphiques ecrits')
