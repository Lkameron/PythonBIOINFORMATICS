## Protein subcellular localisation predictor (UniProt)
https://www.uniprot.org/uniprotkb?query=reviewed%3Atrue+AND+organism_id%3A9606 

## Project overview
This project implements a reproducible data science pipeline to predict a protein’s
subcellular localisation from its amino acid sequence using supervised machine learning.

## Data
- Source: UniProtKB reviewed human proteins  
- Query: reviewed: true AND organism_id:9606  
- Format: TSV (downloaded manually from UniProt)

Columns used:
- Entry (protein ID)
- Sequence (amino acid sequence)
- Subcellular location [CC]

## Target labels
UniProt subcellular localisation annotations are provided as free text and may contain
multiple locations per protein. For a clear supervised learning task, these annotations
were mapped into 5 single-label classes:
- nucleus
- membrane
- cytoplasm
- mitochondrion
- secreted

Proteins not matching these classes were excluded.

## Dataset summary
- Raw dataset: 20,420 proteins
- Clean labelled dataset: 16,837 proteins
- Test set size: 3,368 proteins (20%, stratified)

## Features
Interpretable sequence-derived features were extracted:
- sequence length
- amino acid composition (20 fractional features)
- hydrophobic residue fraction
- non-standard residue count

Total numeric features: 23 (plus id and label columns).

## Models
The following classifiers were trained and compared on the same held-out test set:
- Baseline: DummyClassifier (most frequent class)
- Random Forest
- Linear SVM (with feature scaling)

The best model was selected based on the macro F1 score.

## Performance (best model: Random Forest)
- Accuracy: 0.604
- Macro F1: 0.525

Supporting files:
- results/model_comparison.csv
- results/test_predictions_best.csv
- plots/confusion_matrix.png

## Outputs
The program produces:
- A user-facing prediction file:
  - results/output_predictions.csv (protein id → predicted label)
- Evaluation artefacts:
  - confusion matrix plot (PNG)
  - interactive confusion matrix (HTML)

## Reproducibility
- Fixed random seed (42)
- Dependencies captured in requirements.txt
- Intermediate outputs saved to data_clean/, results/, and plots/

## How to run
From the project root:

```bash
python src/02_clean.py
python src/03_features.py
python src/04_train.py
python src/04_train_compare.py
python src/05_evaluate.py
python src/06_export_output.py
python src/04_train_compare.py
python src/05_evaluate.py
python src/06_export_output.py
