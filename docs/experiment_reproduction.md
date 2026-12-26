# Reproducing the experiment

## Google Colab
1. Open [the notebook in Colab](https://colab.research.google.com/github/inejih-sid-mahame-abderahman/privacy-preserving-smartphone-recovery/blob/main/notebooks/smartphone_recovery_regression.ipynb) (works after the repository is pushed and public). Or upload the `.ipynb` with **File → Upload notebook**.
2. Choose **Runtime → Run all**.
3. Allow the download of `experiment_outputs.zip`, which holds the figures and results.

Colab does not write back to GitHub. To update the repository, unzip the file into your local copy and commit.

## Local
From the repository folder, with Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/smartphone_recovery_regression.ipynb
```

This regenerates `figures/` and `results/`.

## Tested with
Linux, numpy 2.5.4, pandas 3.0.6, matplotlib 3.11.2, scikit-learn 1.9.1. Other versions may change the last decimals.
