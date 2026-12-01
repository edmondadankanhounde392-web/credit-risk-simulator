# Simulateur de risque de crédit

Application pédagogique en **Python** et **Streamlit** pour illustrer l'analyse du risque de crédit d'un emprunteur individuel. Le dépôt comprend également une interface en ligne de commande, utilisable dans **Termux sur Android**.

## Fonctionnalités

- Saisie des caractéristiques du prêt et de la situation financière de l'emprunteur.
- Calcul d'un score de crédit explicable sur 100 points.
- Estimation indicative de la probabilité de défaut (PD).
- Estimation de la perte en cas de défaut (LGD), de l'exposition au défaut (EAD) et de la perte attendue (EL).
- Calcul de la mensualité et du taux d'effort.
- Décision indicative : accord, étude complémentaire ou refus.
- Visualisation de la contribution des critères au score et analyse de sensibilité de la perte attendue.
- Export des résultats au format CSV.
- **Interface Termux** : calcul de l'EL et simulation Monte-Carlo des pertes avec VaR et CVaR.

## Lancer l'application web

Python 3.10 ou plus récent est recommandé.

```bash
git clone https://github.com/edmondadankanhounde392-web/credit-risk-simulator.git
cd credit-risk-simulator
python -m venv .venv
```

Activer l'environnement virtuel :

- Windows : `.venv\\Scripts\\activate`
- Linux/macOS : `source .venv/bin/activate`

Installer les dépendances et lancer l'application :

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Lancer l'interface Termux (Android)

L'interface en ligne de commande utilise uniquement la bibliothèque standard de Python. Aucune installation de NumPy ou Matplotlib n'est nécessaire.

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/edmondadankanhounde392-web/credit-risk-simulator.git
cd credit-risk-simulator
python cli.py
```

Si le dépôt est déjà présent sur le téléphone, exécuter simplement `git pull` dans son dossier, puis `python cli.py`.

## Méthodologie résumée

Le moteur web applique des règles explicites pour calculer un score, puis transforme ce score en PD indicative au moyen d'une fonction logistique paramétrée manuellement.

- **PD** : probabilité de défaut.
- **LGD** : part de l'exposition qui serait perdue en cas de défaut.
- **EAD** : exposition au défaut.
- **EL** : perte attendue, calculée par `PD × EAD × LGD`.
- **VaR** : quantile empirique des pertes au niveau de confiance choisi.
- **CVaR** : moyenne empirique des pertes situées dans la fraction la plus défavorable de la distribution simulée.

La simulation Monte-Carlo suppose des défauts indépendants, une PD constante et une EAD/LGD fixes. Elle est destinée à l'apprentissage et à l'illustration des méthodes quantitatives.

## Tests

```bash
pip install -r requirements.txt
pytest -q
```

## Limites importantes

La PD de l'application web n'est pas issue d'une régression logistique entraînée sur un historique de crédits. Les paramètres ne sont pas calibrés sur un portefeuille réel. La LGD est simplifiée. La simulation Monte-Carlo repose sur des hypothèses volontairement simples. Les résultats sont pédagogiques et ne doivent pas être utilisés pour une véritable décision d'octroi de crédit.

## Structure

```text
.
├── app.py
├── cli.py
├── src/
│   ├── __init__.py
│   ├── credit_risk.py
│   └── monte_carlo.py
├── docs/
│   └── methodology.md
├── tests/
│   ├── test_credit_risk.py
│   └── test_monte_carlo.py
├── requirements.txt
└── README.md
```

## Auteur

Edmond ADANKANHOUNDE — projet personnel de démonstration en statistiques, probabilités et analyse du risque de crédit.
