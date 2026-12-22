import json
import mlflow

# Connexion au serveur MLflow
mlflow.set_tracking_uri('http://127.0.0.1:5000')
mlflow.set_experiment('tp8-explicabilite')

with mlflow.start_run(run_name='xai-foret-v1'):

    # Journaliser les graphiques explicatifs
    for f in [
        'shap_global.png',
        'shap_benali.png',
        'shap_montant.png',
        'pdp_ice.png',
        'monotonie.png'
    ]:
        mlflow.log_artifact('reports/' + f, artifact_path='explications')

    # Journaliser les métriques
    with open('reports/metrics.json', encoding='utf-8') as fichier:
        metrics = json.load(fichier)

    mlflow.log_metrics({
        'f1': metrics['f1'],
        'ecart_fausses_alertes': 0.0105
    })

    # Journaliser la fiche modèle
    mlflow.log_artifact('MODEL_CARD.md')

    # Ajouter une étiquette
    mlflow.set_tag('revue', 'a valider par le metier')

print('Explications et fiche modele journalisees')
