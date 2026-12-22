import numpy as np
from xai_commun import m, CAS

# Fonction de pr?diction
p = lambda d: m.predict_proba(d)[0, 1]

# Situation r?elle
print('Situation reelle       : P =', round(p(CAS), 3))

# Sc?nario 1 : paiement effectu? de jour
c = CAS.copy()
c['nuit'] = 0
print('Meme paiement de jour  : P =', round(p(c), 3))

# Sc?nario 2 : diminuer progressivement le montant
c = CAS.copy()

for v in np.arange(1800, 0, -10):
    c['montant'] = v

    if p(c) < 0.5:
        print(f'Montant <= {v} MAD     : P =', round(p(c), 3))
        break

# Sc?nario 3 : augmenter l'anciennet?
c = CAS.copy()

for a in range(30, 121):
    c['anciennete'] = a

    if p(c) < 0.5:
        print(f'Anciennete >= {a} mois  : P =', round(p(c), 3))
        break
