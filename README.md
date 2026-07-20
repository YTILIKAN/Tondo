# Tondo

**Traducteur automatique open-source pour les langues africaines.**

Tondo fine-tune des modèles de traduction multilingues (NLLB-200, MADLAD-400) sur les paires de langues africaines absentes ou mal couvertes par les systèmes commerciaux (Google Translate, DeepL).

*Tondo* = pont en lingala.

## Mission

Aujourd'hui, pour traduire du mooré vers le français ou du wolof vers l'anglais, il n'existe pratiquement aucune solution open-source. Les modèles commerciaux couvrent le swahili et l'afrikaans, pas le reste. Tondo construit ces ponts manquants.

## Langues cibles (phase 1)

| Paire de langues               | Statut commercial |
|--------------------------------|-------------------|
| Mooré → Français               | Inexistant        |
| Wolof → Français               | Partiel (Google)  |
| Lingala → Français             | Inexistant        |
| Dioula → Français              | Inexistant        |
| Hausa → Anglais                | Partiel           |
| Français → Mooré               | Inexistant        |

## Architecture

```
Tondo/
├── src/
│   ├── tondo/
│   │   ├── __init__.py
│   │   ├── trainer.py        # Fine-tuning NLLB-200 / MADLAD-400
│   │   ├── inference.py       # Inférence locale + batch
│   │   ├── dataset.py         # Préparation datasets (AfroLang-Library)
│   │   ├── evaluate.py        # BLEU, chrF, COMET
│   │   └── api.py             # API REST FastAPI
│   └── app/                   # Démo web (Streamlit / Gradio)
│       └── streamlit_app.py
├── models/                    # Modèles fine-tunés (HF Hub)
├── configs/                   # Configurations d'entraînement
│   └── mooré-fr.yaml
├── notebooks/                 # Exploration
├── tests/
├── requirements.txt
└── README.md
```

## Stack

- **Modèle de base** : NLLB-200 (Meta, 200 langues) / MADLAD-400 (Google)
- **Fine-tuning** : LoRA / QLoRA (faible coût GPU)
- **Données** : AfroLang-Library + OPUS + NLLB-Seed
- **Évaluation** : BLEU, chrF, COMET
- **Hébergement** : HuggingFace Hub (modèles)
- **Démo** : Streamlit / Gradio

## Démarrage rapide

```bash
git clone https://github.com/YTILIKAN/Tondo.git
cd Tondo
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Lancer la démo
streamlit run src/app/streamlit_app.py
```

## Contribuer

Domaines où l'aide est précieuse :
- Fournir des données parallèles pour une paire de langues
- Fine-tuner un modèle sur une nouvelle paire
- Évaluer les traductions (locuteurs natifs)
- Améliorer l'interface de démo
- Ajouter une nouvelle langue africaine

## Licence

MIT — voir [LICENSE](LICENSE).

---

Projet [Y'TILIKAN](https://ytilikan-site.vercel.app) — La tech et l'IA à la portée de l'Afrique francophone.
