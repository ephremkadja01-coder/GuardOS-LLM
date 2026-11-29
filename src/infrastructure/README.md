# Infrastructure Module - Data and Network

**Lead** : Masso
**Role** : Infrastructure and Flow Architect.

## Module Objectives
Code the core infrastructure of the application using a high-performance asynchronous web server. Design the routing pipeline that receives the request, sequentially calls functions from other modules, and logs metrics to a local database.

## Files
- `server.py` : Asynchronous listening server (FastAPI/Uvicorn) and API endpoints.
- `pipeline.py` : Orchestration logic (interception, routing to defense and compliance modules).
- `database.py` : Management of asynchronous connections and transactional log writing.

## Development Guidelines
The entire flow must be non-blocking. The total processing latency must not exceed 150ms. The system must be resilient to concurrent requests.
## 🛠️ Difficultés rencontrées et Apprentissages (Data & Infrastructure)

Dans le cadre de la mise en place de l'architecture Backend et de la collecte de données pour **GuardOS-LLM**, plusieurs défis techniques ont été surmontés :

### 1. Difficultés rencontrées
* **Environnement et exécution du serveur sous Windows :** La commande `uvicorn` n'était pas reconnue directement dans le terminal PowerShell en raison des chemins d'environnement (`PATH`).
  * *Solution :* Exécution via le module Python (`python -m uvicorn main:app --reload`) pour garantir la compatibilité sur toutes les machines de l'équipe.
* **Encodage du fichier `requirements.txt` :** La génération de dépendances sous Windows a produit un fichier en `UTF-16 LE`, incompatible avec l'installation standard sur d'autres systèmes.
  * *Solution :* Conversion propre du fichier en `UTF-8` et ajout de `aiosqlite` pour la gestion asynchrone de la base de données.
* **Orchestration asynchrone et séparation des rôles :** Concevoir une architecture modulaire permettant d'intégrer simultanément les modules de défense (`normalizer.py`), de conformité (`anonymizer.py`) et d'interface (`UI`) sans conflits de code.

### 2. Ce que j'ai appris
* **Data Engineering appliqué à la Data Science :** Avant d'analyser la performance d'un système IA, il est essentiel de construire une pipeline de collecte fiable. La mise en place de SQLite (`aiosqlite`) permet désormais de capturer en temps réel les métriques clés (latences par étape, taux de blocage, statuts HTTP) pour de futures analyses statistiques.
* **Développement d'API modernes avec FastAPI :** Maîtrise de la validation des données avec `Pydantic`, gestion du cycle de vie de l'application (`lifespan` pour initialiser la base de données au démarrage) et configuration du **CORS** pour sécuriser les échanges avec le frontend.
* **Collaboration Git en équipe :** Structuration d'un dépôt propre (exclusion des bases de données locales via `.gitignore`, commits explicites) pour faciliter l'intégration continue entre coéquipiers.
*