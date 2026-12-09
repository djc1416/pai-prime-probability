# Prime Probability Across Increasing Number Ranges

A probability experiment developed for the Stanford Probability for AI course.

## Project Overview

This project investigates how the probability of a randomly selected odd integer being prime changes across increasing numerical ranges.

The experiment uses a Bernoulli probabilistic model to estimate prime probabilities from random samples. These estimates are compared with exact probabilities calculated from the complete set of odd integers in each range and with a theoretical approximation based on the Prime Number Theorem.

## Research Question

**How does the probability that a randomly selected odd integer is prime change across increasing number ranges, and how accurately can a probabilistic model estimate this probability?**

### Hypothesis

The probability that a randomly selected odd integer is prime decreases as the numerical range increases.

## Methodology

Five numerical ranges were selected:

| Range | Training samples | Test samples |
|---|---:|---:|
| 3–100 | 800 | 200 |
| 101–1,000 | 800 | 200 |
| 1,001–10,000 | 800 | 200 |
| 10,001–100,000 | 800 | 200 |
| 100,001–1,000,000 | 800 | 200 |

Only odd integers were considered.

A fixed random seed (`41`) was used to make the experiment reproducible. Sampling was performed with replacement.

### Probabilistic Model

A Bernoulli model was used to represent whether a sampled integer is prime:

- `1`: Prime
- `0`: Composite

The probability for each range was estimated using the maximum likelihood estimator:

$$
\hat{\theta}=\frac{k}{n}
$$

where \(k\) is the number of prime outcomes and \(n\) is the training sample size.

### Evaluation

The experiment includes three probability measurements:

1. **Experimental probability:** estimated from the training sample.
2. **Exact population probability:** calculated by counting all prime odd integers in each range.
3. **Theoretical approximation:** estimated using an integral approximation related to the Prime Number Theorem.

The Brier Score was also calculated using the independent test samples to evaluate the probabilistic predictions.

## Results

| Range | Experimental | Exact |
|---|---:|---:|
| 3–100 | 50.125% | 48.980% |
| 101–1,000 | 31.375% | 31.778% |
| 1,001–10,000 | 22.125% | 23.578% |
| 10,001–100,000 | 19.750% | 18.584% |
| 100,001–1,000,000 | 15.500% | 15.312% |

The experimental estimates follow the decreasing trend observed in the exact population probabilities. The results support the initial hypothesis.

### Visualizations

**Prime Probability Comparison**

![Prime probability comparison](results/figures/prime_probability_comparison.png)

**Absolute Estimation Error**

![Absolute estimation error](results/figures/absolute_estimation_error.png)

## Final Reports

The project includes two PDF report versions:

- [Final Report (PDF)](report/final_report.pdf)
- [Supplementary Report (PDF)](report/supplementary_report.pdf)
- [Report Source (Markdown)](report/final_report.md)

## Project Structure

```text
pai-prime-probability/
├── data/
│   ├── raw/
│   └── processed/
│       └── prime_probability_results.csv
├── notebooks/
│   └── prime_probability_analysis.ipynb
├── report/
│   ├── final_report.md
│   ├── final_report.pdf
│   └── supplementary_report.pdf
├── results/
│   ├── figures/
│   │   ├── prime_probability_comparison.png
│   │   └── absolute_estimation_error.png
│   └── tables/
│       └── prime_probability_results.csv
├── src/
│   ├── __init__.py
│   ├── prime.py
│   ├── sampling.py
│   ├── model.py
│   ├── evaluation.py
│   ├── experiment.py
│   ├── theory.py
│   └── population.py
├── tests/
│   ├── test_prime.py
│   ├── test_sampling.py
│   ├── test_model.py
│   ├── test_evaluation.py
│   ├── test_experiment.py
│   ├── test_theory.py
│   └── test_population.py
├── AI-NOTES.md
├── SOURCES.md
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/djc1416/pai-prime-probability.git
cd pai-prime-probability
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the experiment:

```bash
python main.py
```

Run the test suite:

```bash
pytest
```

## Technologies

- Python
- pandas
- Matplotlib
- pytest
- Jupyter Notebook
- Git and GitHub

## AI Usage

AI assistance was used during the development of this project for technical guidance, code implementation and review, debugging, testing support, and documentation.

The research question, hypothesis, methodological decisions, experiment execution, result analysis, and project development involved active student participation.

A more detailed account of the collaboration is available in [AI-NOTES.md](AI-NOTES.md).

## Sources

References, documentation, and attribution information are available in [SOURCES.md](SOURCES.md).

## Project Status

The experiment, analysis, visualizations, tests, and final reports have been prepared for the Stanford Probability for AI final project.
