# Estimating Prime Probabilities Across Increasing Number Ranges

**Student:** David Enrique Jiménez Carvajal  
**Course:** Stanford Probability for AI

## 1. Research Question

How does the probability that a randomly selected odd integer is prime change across increasing number ranges, and how accurately can a probabilistic model estimate this probability?

My hypothesis was that the probability of selecting a prime number decreases as the numerical range increases. Understanding this pattern is interesting because prime numbers are fundamental to number theory and have important applications in areas such as cryptography.

## 2. Data

No external dataset was used. All experimental observations were generated programmatically using Python.

The experiment considered five inclusive ranges:

- 3–100
- 101–1,000
- 1,001–10,000
- 10,001–100,000
- 100,001–1,000,000

Only odd integers were eligible for selection. For each range, 1,000 observations were randomly sampled with replacement: 800 training observations and 200 test observations. Sampling was uniform among the eligible odd integers, and random seed 41 was used for reproducibility.

Each observation was classified as prime (1) or composite (0).

## 3. Probabilistic Model

A Bernoulli model was used independently for each numerical range. The outcome represents whether a sampled odd integer is prime:

$$Y_i \mid j \sim \operatorname{Bernoulli}(\theta_j)$$

The probability was estimated using maximum likelihood:

$$\hat{\theta}_j = \frac{k_j}{n_j}$$

where \(k_j\) is the number of prime observations in the training sample and \(n_j=800\) is the training sample size.

The estimated probability was then evaluated using the 200 held-out test observations from each range.

## 4. Results and Evaluation

| Number range | Estimated | Exact |
|---|---:|---:|
| 3–100 | 50.13% | 48.98% |
| 101–1,000 | 31.38% | 31.78% |
| 1,001–10,000 | 22.13% | 23.58% |
| 10,001–100,000 | 19.75% | 18.58% |
| 100,001–1,000,000 | 15.50% | 15.31% |

The exact probabilities were calculated by counting all prime numbers among the eligible odd integers in each range.

The model was evaluated on the held-out test data using the Brier score, which measures the mean squared difference between predicted probabilities and observed binary outcomes. The scores were 0.2500, 0.2046, 0.1967, 0.1237, and 0.1172, respectively.

For each range, the training estimate was used as the predicted probability for every observation in the corresponding test sample. Brier scores should be interpreted in the context of each range's different prime probability, rather than as a direct comparison of model quality across ranges.

The largest absolute difference between an estimated and exact probability was approximately 1.45 percentage points. The smallest was approximately 0.19 percentage points.

![Prime probability comparison](../results/figures/prime_probability_comparison.png)

*Figure 1. Experimental, exact, and theoretical prime probabilities across the five numerical ranges.*

![Absolute estimation error](../results/figures/absolute_estimation_error.png)

*Figure 2. Absolute difference between experimental and exact probabilities, measured in percentage points.*

## 5. Confidence and Conclusion

The results support the initial hypothesis: the probability that a randomly selected odd integer is prime decreases across the five increasing numerical ranges.

I have moderate confidence in this conclusion. The exact population probabilities confirm the decreasing pattern, and the experimental estimates are relatively close to those values. However, the experiment uses finite samples and a single random seed, so different samples could produce somewhat different estimates.

The theoretical approximation based on the Prime Number Theorem also follows the decreasing trend, although it is less accurate in the smallest range.

Overall, this project demonstrates how a simple Bernoulli model can estimate prime-number probabilities and how its predictions can be evaluated using held-out data.

## 6. Sources

- Stanford Probability for AI course materials.
- Wolfram MathWorld, *Prime Number Theorem*: https://mathworld.wolfram.com/PrimeNumberTheorem.html
- NIST Digital Library of Mathematical Functions, Section 27.12: https://dlmf.nist.gov/27.12