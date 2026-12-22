import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

# Charger les donn?es
df = pd.read_csv('data/transactions.csv')

# Simuler le r?sultat de l'enqu?te, connu apr?s coup
rng = np.random.default_rng(1)

df['statut_enquete'] = np.where(
    rng.random(len(df)) < 0.97,
    df['fraude'],
    1 - df['fraude']
)

# S?parer les variables explicatives et la cible
X, y = df.drop(columns='fraude'), df['fraude']

# Diviser les donn?es
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Entra?ner le mod?le
m = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    random_state=42
).fit(Xtr, ytr)

# ?valuer le mod?le
print('F1 avec la colonne :', round(f1_score(yte, m.predict(Xte)), 4))

# Calculer l'importance des variables
r = permutation_importance(
    m, Xte, yte,
    scoring='f1',
    n_repeats=5,
    random_state=0
)

print(
    pd.Series(
        r.importances_mean,
        index=X.columns
    ).sort_values(ascending=False).round(3).to_string()
)

# Sauvegarder le mod?le et les donn?es
joblib.dump(m, 'models/model_fuite.pkl')
df.to_csv('data/transactions_fuite.csv', index=False)

print('Modele et donnees avec fuite ecrits')
