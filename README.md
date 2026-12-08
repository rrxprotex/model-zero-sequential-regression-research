# Model Zero — Sequential Regression Research (v0.1.0)

**A minimal, reproducible research note about warm-starting a polynomial regression model from a trained linear baseline.**

> **Research status:** exploratory technical report, not peer reviewed. This release does not claim a new machine-learning algorithm. The single experiment shows that a quadratic model fits one known synthetic quadratic dataset better than a linear model; it does not isolate the benefit of parameter inheritance.

## Start here

- Read [`MANUSCRIPT_EN.md`](MANUSCRIPT_EN.md) for the research note.
- Run [`model_zero_deney01.py`](model_zero_deney01.py) to reproduce the experiment.
- Compare the output with [`RESULTS.txt`](RESULTS.txt).
- Read [`PUBLICATION_AND_RIGHTS.md`](PUBLICATION_AND_RIGHTS.md) before making this repository public.

## Run

Requires Python 3.9 or later. No third-party packages are required.

```bash
python model_zero_deney01.py
```

## Experiment at a glance

Synthetic data-generating function:

\[
y=3x+5+2x^2
\]

Training inputs: `x = 1, 2, ..., 8`  
Test inputs: `x = 9, 10`

| Model | Training MSE | Test MSE |
|---|---:|---:|
| Linear baseline | 84.00000000 | 1700.00000000 |
| Warm-started quadratic expansion | 0.00959806 | 0.17301106 |

**Interpretation:** the second model has an extra quadratic feature and starts from the first model's learned linear coefficients. Since model capacity and initialization both change, these figures do not prove that inheritance itself improves performance. A same-architecture from-scratch control is required.

## Repository contents

```text
MANUSCRIPT_EN.md              Research note
model_zero_deney01.py         Reproducible Python experiment
RESULTS.txt                   Captured console output
REFERENCES.bib                Bibliographic records
PUBLICATION_AND_RIGHTS.md     Public-disclosure and rights checklist
RELEASE_CHECKLIST_TR.md       Pre-release checklist (historical record)
CITATION.cff                  Citation metadata
SHA256SUMS.txt                File integrity checksums
```

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff).

## Author and contact

Author: Hakan Diler  
Contact: [github.com/rrxprotex](https://github.com/rrxprotex)

## License

No open-source license is included in this release. See [`PUBLICATION_AND_RIGHTS.md`](PUBLICATION_AND_RIGHTS.md). Do not add an MIT, Apache-2.0, or other reuse license unless you have intentionally decided to grant those permissions.
