# Documentation complète du projet — Benchmark LLM Pédagogique

**Cours :** Didactique de l'Informatique — Université de Genève  
**Objectif :** Comparer la qualité des exercices Python générés par différents modèles LLM pour un public débutant

---

## Vue d'ensemble

Ce projet est un outil de **benchmarking multi-fournisseurs** qui envoie des prompts pédagogiques à plusieurs interfaces de modèles de langage (LLM) et sauvegarde leurs réponses au format Quarto (`.qmd`). Il permet d'évaluer et de comparer la pertinence didactique des exercices générés selon différents paramètres (niveau de guidage, contexte thématique, type d'exercice).

---

## Arborescence complète

```
app/
├── .vscode/
│   └── settings.json               # Configuration de l'environnement VS Code / Conda
│
├── prompts/
│   ├── system_prompt.txt           # Méta-prompt : cadre pédagogique de génération d'exercices
│   ├── user_prompt_1.txt           # Exercice unique, fort guidage, contexte géométrie
│   ├── user_prompt_2.txt           # Exercice unique, sans guidage, contexte scientifique
│   └── user_prompt_3.txt           # Série de 3 exercices, fort guidage, contexte réel
│
├── responses/                      # Réponses générées, organisées par prompt / fournisseur / modèle
│   ├── user_prompt_1/
│   │   ├── anthropic/claude-opus-4-7/
│   │   ├── openai/gpt-5.4/
│   │   ├── mistral/mistral-large-latest/
│   │   ├── infomaniak/mistral3/
│   │   └── publicai/swiss-ai-apertus-70b-instruct/
│   ├── user_prompt_2/
│   ├── user_prompt_3/
│   └── user_prompt_*_selection/    # Réponses manuellement sélectionnées (meilleures)
│
├── archive/                        # Anciennes réponses et statistiques archivées
│
├── tests/
│   ├── connections.ipynb           # Carnet de test des connexions aux interfaces
│   └── openai.ipynb                # Carnet de démonstration du flux complet OpenAI
│
├── config.py                       # Clés d'accès aux interfaces de tous les fournisseurs
├── lib.py                          # Fonctions utilitaires partagées
├── model.py                        # Classe abstraite ModelRunner (interface commune)
├── run.py                          # Script principal — orchestre tous les fournisseurs
├── run_anthropic.py                # Exécuteur Anthropic (Claude)
├── run_openai.py                   # Exécuteur OpenAI (GPT)
├── run_mistral.py                  # Exécuteur Mistral (interface directe)
├── run_infomaniak.py               # Exécuteur Infomaniak (Mistral hébergé)
├── run_publicai.py                 # Exécuteur PublicAI (Swiss AI / Apertus)
├── run_ollama.py                   # Exécuteur Ollama (modèles locaux)
├── rename_ext.py                   # Utilitaire de conversion d'extension .txt → .qmd
├── requirements.txt                # Dépendances Python
├── statistics.txt                  # Journal des métriques d'exécution (temps, mots)
├── statistics2.txt                 # Journal alternatif / archivé
├── README.md                       # Documentation en anglais
└── README_FR.md                    # Documentation en français
```

---

## Fichiers de configuration

### `config.py`

**Rôle :** Centralise toutes les clés d'accès nécessaires aux différents fournisseurs.

```python
API_KEYS = {
    "OPENAI_API_KEY": "...",
    "ANTHROPIC_API_KEY": "...",
    "INFOMANIAK_API_KEY": "...",
    "PUBLICAI_API_KEY": "...",
    "MISTRAL_API_KEY": "..."
}
```

Les clés sont importées dans chaque exécuteur via `from config import API_KEYS`. Ollama n'en a pas besoin car il tourne localement.

> **Limitation de sécurité :** les clés sont stockées en dur dans le code. Pour un usage en production ou partagé, il faudrait les déplacer dans des variables d'environnement ou un fichier `.env` (non versionné).

---

### `requirements.txt`

**Rôle :** Déclare les dépendances Python minimales du projet.

```
anthropic
openai
ollama
requests
```

Le paquet `mistralai` est implicitement requis pour `run_mistral.py` mais absent du fichier.

---

### `.vscode/settings.json`

**Rôle :** Configure l'environnement de développement VS Code pour utiliser Conda comme gestionnaire d'environnement et de paquets par défaut.

---

## Infrastructure du benchmark

### `model.py` — Classe abstraite `ModelRunner`

**Rôle :** Définit l'interface commune à tous les exécuteurs et implémente le flux d'exécution partagé.

**Méthodes abstraites (à implémenter dans chaque exécuteur) :**

| Méthode | Rôle |
|---|---|
| `list_models()` | Retourne la liste des modèles disponibles chez le fournisseur |
| `call_model(system_prompt, user_prompt)` | Appelle l'interface et retourne le texte de la réponse |

**Méthode concrète :**

`run(prompt_id)` — Orchestre l'exécution complète :
1. Charge le prompt système depuis `prompts/system_prompt.txt`
2. Charge le prompt utilisateur selon `prompt_id` (1, 2 ou 3)
3. Démarre le chronomètre (`time.perf_counter()`)
4. Appelle `call_model()`
5. Arrête le chronomètre
6. Compte les mots de la réponse
7. Sauvegarde la réponse (`.qmd`) dans `responses/`
8. Enregistre les métriques dans `statistics.txt`

---

### `lib.py` — Fonctions utilitaires

**Rôle :** Regroupe les fonctions de bas niveau utilisées par tous les exécuteurs.

| Fonction | Description |
|---|---|
| `parse_args()` | Analyse les arguments en ligne de commande : `-p` (indice du prompt), `-m` (modèle) |
| `load_prompt(file_path)` | Lit et retourne le contenu d'un fichier texte |
| `load_system_prompt()` | Charge `prompts/system_prompt.txt` |
| `load_user_prompt(index)` | Charge `prompts/user_prompt_{index}.txt` |
| `save_response(prompt_folder, runner_folder, model, text)` | Sauvegarde la réponse dans un fichier `.qmd` auto-incrémenté |
| `save_statistics(prompt_id, runner, model, elapsed, words)` | Enregistre une ligne dans `statistics.txt` |

`save_response()` génère automatiquement des noms de fichiers de type `{model}_response_N.qmd` en incrémentant `N` pour ne pas écraser les réponses existantes.

---

### `run.py` — Orchestrateur principal

**Rôle :** Lance séquentiellement tous les fournisseurs configurés sur un prompt donné.

**Utilisation :**
```bash
python run.py -p 1   # Exécute tous les exécuteurs avec user_prompt_1.txt
python run.py -p 3   # Exécute tous les exécuteurs avec user_prompt_3.txt
```

Le script appelle les fonctions `main()` de chaque exécuteur l'une après l'autre. Certains appels peuvent être mis en commentaire pour exclure un fournisseur d'une session de benchmark.

---

## Exécuteurs par fournisseur

### `run_anthropic.py` — Anthropic (Claude)

**Classe :** `AnthropicRunner(ModelRunner)`  
**Bibliothèque :** `anthropic`  
**Modèle par défaut :** `claude-opus-4-7`

**Modèles disponibles :** claude-opus-4-7, claude-sonnet-4-6, claude-opus-4-5, claude-haiku-4-5, et variantes datées.

**Appel à l'interface :**
```python
client.messages.create(
    model=self.model,
    max_tokens=4096,
    system=system_prompt,
    messages=[{"role": "user", "content": user_prompt}]
)
```

---

### `run_openai.py` — OpenAI (GPT)

**Classe :** `OpenAIRunner(ModelRunner)`  
**Bibliothèque :** `openai`  
**Modèle par défaut :** `gpt-5.4`

**Modèles disponibles :** gpt-4, gpt-3.5-turbo, gpt-5.4, gpt-5.4-mini, gpt-5.4-nano, o1, o3-mini, et variantes.

**Appel à l'interface :** Utilise `client.responses.create()` avec `instructions` (prompt système) et `input` (prompt utilisateur), interface légèrement différente de l'interface de dialogue classique.

---

### `run_mistral.py` — Mistral (interface directe)

**Classe :** `MistralRunner(ModelRunner)`  
**Bibliothèque :** `mistralai`  
**Modèle par défaut :** `mistral-large-latest`  
**Délai maximal :** 120 secondes

**Modèles disponibles :** mistral-large-latest, mistral-medium-latest, mistral-small-latest, codestral-latest, devstral-latest, et variantes datées.

**Appel à l'interface :** Complétion de dialogue standard avec les rôles `system` / `user`.

---

### `run_infomaniak.py` — Infomaniak (Mistral hébergé)

**Classe :** `InfomaniakRunner(ModelRunner)`  
**Protocole :** REST (bibliothèque `requests`)  
**URL de base :** `https://api.infomaniak.com`  
**Identifiant produit :** `108113`  
**Modèle par défaut :** `mistral3` (Mistral-Small-3.2-24B-Instruct)

**Points d'accès utilisés :**
- Liste des modèles : `GET /1/ai/108113/openai/models`
- Complétion : `POST /2/ai/108113/openai/v1/chat/completions`

Cet exécuteur utilise l'interface Infomaniak pour accéder à des modèles Mistral hébergés en Suisse, sans dépendre de la bibliothèque Mistral.

---

### `run_publicai.py` — PublicAI (Swiss AI / Apertus)

**Classe :** `PublicAIRunner(ModelRunner)`  
**Protocole :** REST compatible OpenAI  
**URL de base :** `https://api.publicai.co/v1`  
**Modèle par défaut :** `swiss-ai/apertus-70b-instruct`

**Modèles disponibles :** apertus-8b-instruct, apertus-70b-instruct, variantes Llama, OLMo, et autres modèles à source ouverte.

Cet exécuteur donne accès aux modèles **Apertus**, développés par le projet Swiss AI et entraînés spécifiquement pour le contexte européen et suisse.

---

### `run_ollama.py` — Ollama (exécution locale)

**Classe :** `OllamaRunner(ModelRunner)`  
**Bibliothèque :** `ollama`  
**Modèle par défaut :** `mistral` (7 milliards de paramètres)  
**Aucune clé d'accès requise**

**Modèles disponibles localement :** mistral, MichelRosselli/apertus.

Permet d'exécuter les benchmarks entièrement en local, sans envoyer de données à des services tiers. Nécessite qu'Ollama soit installé et en cours d'exécution sur la machine.

---

## Fichiers de prompts

### `prompts/system_prompt.txt`

**Rôle :** Définit le cadre pédagogique complet pour la génération d'exercices. C'est le prompt le plus important du projet — il conditionne la forme et le contenu de toutes les réponses.

**Contenu structuré en sections :**

1. **Rôle de l'agent** — Expert en didactique Python pour débutants
2. **Objectif d'apprentissage** — Enseigner les fonctions Python selon la taxonomie de Bloom (compréhension → application → analyse)
3. **Paramètres fixes** — Notion cible : fonctions ; langage : Python ; complexité algorithmique : faible ; paramètres : 0-3 ; valeur de retour : 1
4. **Constructions interdites** — Boucles, conditions, try/except, listes, tuples, dictionnaires, imports, `input()`, lambda, récursion, programmation orientée objet, chaînes formatées
5. **Paramètres variables** — Type d'exercice, niveau de guidage, contexte thématique, nombre d'exercices, progression
6. **Format de réponse attendu** — Document Quarto avec métadonnées YAML, sections *Consignes*, *Guidage*, *Solution*, *Explication*

**Format Quarto imposé :**
```markdown
---
title: "Titre de l'exercice"
format: html
---

## Consignes
...

## Guidage
```python
def ma_fonction(...):
    # À compléter
    pass
```

## Solution
```python
def ma_fonction(...):
    return ...
```

## Explication
...
```

---

### `prompts/user_prompt_1.txt`

**Rôle :** Demande un exercice unique avec fort guidage dans un contexte géométrique.  
**Paramètres activés :** type = unique, guidage = fort, contexte = géométrie  
**Objectif pédagogique :** Introduction aux fonctions — les écrire et les appeler

---

### `prompts/user_prompt_2.txt`

**Rôle :** Demande un exercice unique sans guidage dans un contexte scientifique.  
**Paramètres activés :** type = unique, guidage = aucun, contexte = scientifique  
**Objectif pédagogique :** Approfondissement de la compréhension des fonctions (autonomie)

---

### `prompts/user_prompt_3.txt`

**Rôle :** Demande une série de 3 exercices avec fort guidage initial dans un contexte réel, avec progression décroissante du guidage.  
**Paramètres activés :** type = série, guidage = fort→décroissant, contexte = vie réelle, n = 3, progression = croissante  
**Objectif pédagogique :** Apprentissage complet des fonctions avec montée en autonomie progressive

---

## Répertoire `responses/`

**Rôle :** Stocke toutes les réponses générées, organisées hiérarchiquement.

**Structure :**
```
responses/
└── user_prompt_{1|2|3}/
    └── {exécuteur}/            # anthropic, openai, mistral, infomaniak, publicai
        └── {modèle}/           # claude-opus-4-7, gpt-5.4, etc.
            └── {modèle}_response_N.qmd
```

Les fichiers `.qmd` (Quarto Markdown) sont directement utilisables dans un environnement Quarto pour générer des documents HTML, PDF ou des présentations, permettant de visualiser les exercices générés avec une mise en forme complète.

Les sous-dossiers `user_prompt_*_selection/` contiennent des réponses **manuellement sélectionnées** comme étant les meilleures, pour comparaison ou utilisation directe dans l'enseignement.

---

## Fichiers de statistiques

### `statistics.txt` / `statistics2.txt`

**Rôle :** Journaux des métriques d'exécution de chaque appel à une interface.

**Format d'une ligne :**
```
PromptID:1, Runner:anthropic, Model:claude-opus-4-7, ElapsedTime:8.4s, Words:923
```

**Observations tirées des données (40+ exécutions) :**

| Fournisseur | Temps typique | Nombre de mots |
|---|---|---|
| PublicAI (apertus-70b) | 0,2–0,4 s | 1675–1987 |
| Anthropic (Claude) | 5–15 s | 700–1300 |
| OpenAI (GPT) | 3–120 s | 500–1200 |
| Mistral | 8–40 s | 400–900 |
| Infomaniak (mistral3) | 5–20 s | 263–766 |

> Le temps très court de PublicAI suggère un possible cache côté serveur.

---

## Utilitaires

### `rename_ext.py`

**Rôle :** Script de migration ponctuelle pour convertir les réponses sauvegardées en `.txt` vers l'extension `.qmd`.

**Comportement :**
1. Copie récursive de `responses/` vers `responses_qmd/`
2. Renommage de tous les fichiers `.txt` en `.qmd`
3. (Optionnel, mis en commentaire) Ajout d'un en-tête YAML Quarto et suppression des séparateurs horizontaux `---`

Ce script a servi à la transition initiale vers le format Quarto ; il n'est plus destiné à une utilisation régulière.

---

## Carnets de test

### `tests/connections.ipynb`

**Rôle :** Valide les connexions à toutes les interfaces (6 fournisseurs).

**Contenu :**
- Liste des modèles disponibles pour chaque fournisseur
- Appel de test avec un prompt simple (« Bonjour, comment t'appelles-tu ? »)
- Affichage des réponses pour vérification rapide

Utilisé en phase de configuration pour s'assurer que toutes les clés d'accès sont valides et que les points d'accès répondent correctement.

---

### `tests/openai.ipynb`

**Rôle :** Démontre le flux complet de bout en bout avec OpenAI.

**Étapes :**
1. Chargement des prompts depuis les fichiers
2. Appel à l'interface OpenAI
3. Sauvegarde de la réponse dans `responses/openai/openai_response_N.txt`

Ce carnet documente le flux d'usage avant la refactorisation en architecture orientée objet.

---

## Flux de données complet

```
python run.py -p 1
        │
        ▼
   run.py (orchestrateur)
        │
        ├──► run_anthropic.main(model="claude-opus-4-7", prompt_id=1)
        ├──► run_openai.main(model="gpt-5.4", prompt_id=1)
        ├──► run_mistral.main(model="mistral-large-latest", prompt_id=1)
        ├──► run_infomaniak.main(model="mistral3", prompt_id=1)
        └──► run_publicai.main(model="swiss-ai/apertus-70b-instruct", prompt_id=1)
                    │
                    ▼
           XxxRunner(model).run(prompt_id=1)
                    │                              [ModelRunner.run()]
                    ├── load_system_prompt()  ───► prompts/system_prompt.txt
                    ├── load_user_prompt(1)   ───► prompts/user_prompt_1.txt
                    ├── perf_counter() départ
                    ├── call_model(sys, user)  ──► interface externe / locale
                    ├── perf_counter() arrêt
                    ├── len(response.split())
                    ├── save_response()  ────────► responses/user_prompt_1/{exécuteur}/{modèle}/{modèle}_response_N.qmd
                    └── save_statistics() ───────► statistics.txt
```

---

## Patrons de conception

| Patron | Fichier(s) | Description |
|---|---|---|
| Classe abstraite (ABC) | `model.py` | Interface commune à tous les exécuteurs |
| Stratégie | `run_*.py` | Chaque exécuteur implémente `call_model()` différemment |
| Séparation configuration / logique | `config.py` + `lib.py` | Clés et utilitaires découplés des exécuteurs |
| Prompts externalisés | `prompts/*.txt` | Les prompts sont des données, pas du code |
| Nommage auto-incrémenté | `lib.py:save_response()` | Évite d'écraser les réponses existantes |
| Format de sortie unifié | Quarto `.qmd` | Toutes les réponses sont dans le même format exploitable |

---

## Résumé des dépendances

```
anthropic       ──► run_anthropic.py
openai          ──► run_openai.py
mistralai       ──► run_mistral.py
requests        ──► run_infomaniak.py, run_publicai.py
ollama          ──► run_ollama.py
```

**Optionnel :** Ollama installé localement + modèles téléchargés (`ollama pull mistral`)

---

## Commandes d'utilisation

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer tous les fournisseurs sur le prompt 1
python run.py -p 1

# Lancer un fournisseur spécifique
python run_anthropic.py -p 2 -m claude-sonnet-4-6
python run_openai.py -p 1
python run_mistral.py -p 3 -m mistral-large-latest
python run_ollama.py -p 1 -m mistral

# Tester les connexions aux interfaces (Jupyter)
jupyter notebook tests/connections.ipynb
```
