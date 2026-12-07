# Trading App

Application de trading crypto : un robot de trading Python (stratégie de croisement de moyennes mobiles sur Kraken) et une API FastAPI avec un tableau de bord web minimal.

## Stack

* **Python 3.10+** (asyncio)
* **FastAPI** + Uvicorn (API et dashboard)
* **aiohttp** (appels à l'API REST Kraken)
* **python-dotenv** (configuration)

## Fonctionnement

* **`bot.py`** : robot autonome. Boucle sur une stratégie de croisement SMA (5/20) et passe des ordres de type market via l'API Kraken.
* **`app/`** : API FastAPI (`uvicorn`) exposant solde, ticker, chandeliers OHLC, ordres ouverts, historique et placement d'ordres. Le dashboard (`static/`) affiche solde, ordres et historique.

### Mode démo / mode live

Le service démarre **en mode démo par défaut** : aucun ordre réel n'est passé, les réponses sont simulées.

Pour passer en mode live, il faut **les deux** :

1. des identifiants API Kraken valides (`KRAKEN_API_KEY` / `KRAKEN_API_SECRET`) ;
2. `TRADING_DEMO_MODE=0`.

Des identifiants valides seuls ne suffisent pas à activer le mode live.

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # puis renseigner les variables

# API + dashboard
uvicorn app.main:app --reload   # http://localhost:8000

# Robot de trading
python bot.py
```

## Configuration

Copier `.env.example` vers `.env` :

| Variable | Rôle | Défaut |
|---|---|---|
| `KRAKEN_API_KEY` | Clé API Kraken | vide (démo) |
| `KRAKEN_API_SECRET` | Secret API Kraken | vide (démo) |
| `TRADING_DEMO_MODE` | `1` = démo, `0` = live | `1` |
| `API_TOKEN` | Token exigé dans l'en-tête `X-API-Key` pour `POST /api/order` | vide (endpoint désactivé) |
| `CORS_ORIGINS` | Origines CORS autorisées, séparées par des virgules | `http://localhost:8000` |

## Docker

```bash
docker compose up --build
```

L'API est exposée sur http://localhost:8000. Les variables du `.env` sont transmises au conteneur.

## Avertissement

Le trading algorithmique comporte un risque de perte en capital. Cette application est fournie à titre pédagogique : testez la stratégie en mode démo, et n'utilisez jamais des clés API disposant de droits de retrait. Vérifiez la réglementation applicable dans votre pays avant tout usage réel.
