
# Causal Inference Playground

This repository is a hands-on sandbox for exploring causal inference methods using Python.

## Structure

- `notebooks/` contains self-contained notebooks implementing different causal methods:
  - Difference-in-Differences (DiD)
  - Uplift Modeling with Meta-Learners
  - Causal Forest vs X-Learner comparison
  - Uplift Decile Analysis

- `data/` contains synthetic datasets for experimentation.

- `utils/` contains scripts to generate synthetic data.

## Getting Started

```bash
git clone https://github.com/your-username/causal_inference_playground.git
cd causal_inference_playground
pip install -r requirements.txt
jupyter notebook
```

## Requirements

- Python 3.8+
- pandas, numpy, matplotlib, seaborn
- scikit-learn, causalml, econml, statsmodels
