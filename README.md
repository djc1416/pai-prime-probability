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

## Project Structure

```text
pai-prime-probability/
├── data/
│   ├