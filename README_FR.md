# Comparateur de LLM pour la génération d'exercices Python

Ce projet compare plusieurs modèles de langage en leur envoyant les mêmes consignes pédagogiques afin d'évaluer les réponses produites. Le cas d'usage visé est la génération d'exercices de programmation Python pour des étudiantes et étudiants débutants dans le cadre du cours "Didactique de l'Informatique" à l'Université de Genève.

## Objectif

Pour un prompt utilisateur donné, l'application :

1. charge un prompt système et un prompt utilisateur depuis le dossier `prompts/` ;
2. envoie ces prompts aux modèles configurés chez plusieurs fournisseurs ;
3. enregistre chaque réponse dans un fichier texte distinct sous `responses/` ;
4. ajoute des statistiques d'exécution dans `statistics.txt` ;
5. conserve l'historique des exécutions précédentes grâce à une numérotation automatique des fichiers.

## Fournisseurs et modèles utilisés

| Fournisseur | Modèles exécutés par défaut |
|---|---|
| OpenAI | `gpt-5.4`, `gpt-5.3-codex` |
| Anthropic | `claude-opus-4-7`, `claude-sonnet-4-6` |
| PublicAI | `swiss-ai/apertus-70b-instruct`, `swiss-ai/apertus-8b-instruct` |
| Infomaniak | `mistral3` |
| Ollama | `mistral` |

Le script principal `run.py` exécute l'ensemble de ces fournisseurs séquentiellement pour un même prompt.

## Structure du projet

```text
.
├── config.py
├── lib.py
├── model.py
├── run.py
├── run_anthropic.py
├── run_infomaniak.py
├── run_ollama.py
├── run_openai.py
├── run_publicai.py
├── requirements.txt
├── statistics.txt
├── statistics_archive.txt
├── prompts/
│   ├── system_prompt.txt
│   ├── user_prompt_1.txt
│   ├── user_prompt_2.txt
│   └── user_prompt_3.txt
├── responses/
├── responses_archive/
└── tests/
    ├── connections.ipynb
    └── openai.ipynb
```

## Fonctionnement

Le comportement commun est défini dans `model.py` :

- chargement du prompt système et du prompt utilisateur ;
- appel du modèle ;
- mesure du temps d'exécution ;
- comptage approximatif du nombre de mots ;
- sauvegarde des statistiques ;
- enregistrement de la réponse dans un nouveau fichier sans écraser les résultats précédents.

Les fonctions utilitaires de `lib.py` gèrent :

- l'analyse des arguments de ligne de commande ;
- le chargement des prompts ;
- l'enregistrement des statistiques ;
- la sauvegarde incrémentale des réponses.

## Installation

### 1. Créer un environnement virtuel avec mamba

```bash
mamba create -n didinfo python=3.11
mamba activate didinfo
```

> Si mamba n'est pas installé, vous pouvez utiliser conda à la place (`conda create ...`, `conda activate ...`), ou créer un environnement virtuel Python standard :
> ```bash
> python -m venv .venv
> source .venv/bin/activate   # macOS/Linux
> .venv\Scripts\activate      # Windows
> ```

### 2. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

### 3. Installer Ollama (pour les modèles locaux)

Pour les tests locaux avec Ollama :

1. Télécharger et installer Ollama depuis [ollama.com](https://ollama.com)
2. Lancer le service Ollama
3. Télécharger les modèles nécessaires :

```bash
ollama pull mistral
```

## Configuration

Les clés d'API sont lues depuis `config.py`. Le code attend une structure de ce type :

```python
api_keys = {
    "OPENAI_API_KEY": "...",
    "ANTHROPIC_API_KEY": "...",
    "INFOMANIAK_API_KEY": "...",
    "PUBLICAI_API_KEY": "...",
}
```

Remarque : pour un usage partagé ou une mise en dépôt public, il est préférable d'utiliser des variables d'environnement plutôt que de stocker les secrets directement dans le code.

## Utilisation

### Exécuter tous les fournisseurs

La commande suivante exécute tous les runners configurés avec le prompt utilisateur `1` :

```bash
python run.py -p 1
```

### Exécuter un fournisseur spécifique

Exemples :

```bash
python run_openai.py -p 2
python run_anthropic.py -p 2
python run_infomaniak.py -p 3
python run_ollama.py -p 1
python run_publicai.py -p 1
```

### Choisir explicitement un modèle

Chaque script individuel accepte aussi l'option `-m` :

```bash
python run_openai.py -p 1 -m gpt-5.4
python run_publicai.py -p 1 -m swiss-ai/apertus-8b-instruct
```

Si aucun modèle n'est fourni, chaque script utilise son modèle par défaut.

## Format des sorties

Les réponses sont enregistrées dans une arborescence de la forme :

```text
responses/
└── user_prompt_1/
    └── openai/
        └── gpt-5.4/
            ├── gpt-5.4_response_1.txt
            ├── gpt-5.4_response_2.txt
            └── ...
```

Le nom du fichier est incrémenté automatiquement pour éviter tout écrasement.

Les statistiques sont ajoutées à la fin de `statistics.txt` sous une forme proche de :

```text
PromptID:1, Runner:openai, Model:gpt-5.4, ElapsedTime:1.234s, Words:350
```

## Prompts pédagogiques

Le prompt système décrit un cadre de génération d'exercices Python pour débutants. Les réponses attendues suivent une structure pédagogique stable, avec notamment :

- des consignes ;
- un code de base ;
- une solution ;
- une explication.

Les variantes `user_prompt_1.txt`, `user_prompt_2.txt` et `user_prompt_3.txt` permettent de comparer les sorties selon différentes formulations utilisateur.

## Tests et exploration

Le dossier `tests/` contient des notebooks Jupyter utiles pour explorer les connexions API et faire des essais ciblés.

## Limites actuelles

- les clés d'API sont centralisées dans `config.py` ;
- la gestion des erreurs réseau ou des réponses invalides est minimale ;
- les statistiques stockent uniquement le temps d'exécution et le nombre de mots ;
- les résultats sont enregistrés en texte brut, sans format structuré pour une analyse automatique plus poussée.

## Pistes d'amélioration

1. déplacer les secrets vers des variables d'environnement ;
2. ajouter une gestion d'erreurs plus robuste pour chaque fournisseur ;
3. exporter les résultats et statistiques en CSV ou JSON ;
4. automatiser l'analyse comparative de la qualité pédagogique des réponses ;
5. ajouter des tests unitaires pour les utilitaires et les runners.
