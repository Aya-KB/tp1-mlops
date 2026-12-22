import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

# Charger le modele normal du TP 3 (sans fuite de donnees)
m = joblib.load('models/model.pkl')

# Charger les donnees normales
df = pd.read_csv('data/transactions.csv')

# Separer les variables explicatives et la cible
X, y = df.drop(columns='fraude'), df['fraude']

# Meme decoupage des donnees
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Cas de test : Mme Benali
CAS = pd.DataFrame([{
    'montant': 1800.0,
    'anciennete': 30,
    'freq_24h': 4,
    'nuit': 1
}])[X.columns]
