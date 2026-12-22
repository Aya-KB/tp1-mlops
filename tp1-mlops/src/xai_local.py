import shap

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
from xai_commun import m, CAS

# Explication exacte du mod?le pour les arbres
ex = shap.TreeExplainer(m)

# Classe 1 = fraude
e = ex(CAS)[0, :, 1]

# Afficher la valeur de base
print('Moyenne du modele :', round(float(e.base_values), 4))

# Afficher les contributions SHAP
for nom, c in sorted(
    zip(CAS.columns, e.values),
    key=lambda t: -abs(t[1])
):
    print(f'{nom:11s} {c:+.4f}')

# V?rifier la somme des contributions
print('Somme             :', round(float(e.base_values + e.values.sum()), 4))

# Comparer avec la pr?diction
print('Prediction        :', round(m.predict_proba(CAS)[0, 1], 4))

# G?n?rer le graphique Waterfall
shap.plots.waterfall(e, show=False)

plt.tight_layout()
plt.savefig('reports/shap_benali.png', dpi=120)
plt.close()
