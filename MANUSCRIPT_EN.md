# A Minimal Demonstration of Warm-Started Polynomial Model Expansion from a Linear Baseline

**Research note — Version 0.1.0 — 8 December 2026**  
**Author:** Hakan Diler 
**Status:** Exploratory technical report; not peer reviewed

> **Scope statement.** This note documents one small, deterministic, synthetic regression experiment. It does not claim a new machine-learning algorithm, a new theory of knowledge transfer, or evidence that parameter inheritance is superior to training the expanded model from scratch.

## Abstract

This note reports a minimal experiment in which a linear regression model is trained first and its learned parameters are used to initialize an expanded polynomial regression model. Synthetic observations are generated from the function \(y=3x+5+2x^2\). The first model uses a linear hypothesis, while the second model adds a quadratic feature and starts from the first model's learned linear coefficients. On the specified split (eight training observations and two test observations), the linear baseline obtains a test mean squared error (MSE) of 1700.0, while the expanded model obtains 0.17301106. The expanded model's fitted coefficients are close to the coefficients used to generate the data. This result illustrates that an expanded hypothesis class can fit the synthetic quadratic relationship in this setup. It does **not** isolate the effect of warm-start initialization: the second model has an additional feature and a greater representational capacity, and no same-architecture from-scratch control was included. The experiment is therefore presented as a reproducible educational baseline and a starting point for controlled studies of parameter inheritance, freezing, prediction transfer, and sequential model expansion.

**Keywords:** linear regression; polynomial regression; parameter initialization; warm start; model expansion; gradient descent; synthetic experiment; reproducibility

## 1. Introduction

A simple way to study sequential model construction is to train a restricted model, retain its learned parameters, and use those parameters to initialize a model with a richer hypothesis class. The central question motivating this experiment is:

> Can a second regression model start from parameters learned by a first model and then fit an additional mathematical relationship by expanding its feature representation?

The experiment below is intentionally small. Its purpose is to make the parameter transfer operation explicit and reproducible, not to establish a new method or to make claims about large neural networks.

The phrase **parameter inheritance** is used descriptively in this note. In this implementation, it means that two learned scalar parameters from the first regression model are copied into corresponding parameter positions of the second model before training. The second model is then allowed to update those parameters.

## 2. Relation to prior work

The experiment is related to several established areas, but it should not be conflated with them.

### 2.1 Polynomial regression and feature expansion

Polynomial regression extends a linear predictor with transformed input features such as \(x^2\). The resulting model remains linear in its coefficients even though it can represent a nonlinear relationship in the original input. In this experiment, the quadratic feature is supplied explicitly; the model does not discover the need for that feature by itself.

### 2.2 Parameter transfer and fine-tuning

Transfer learning studies the reuse of parameters or representations learned in one setting in another setting. Yosinski et al. investigate the transferability of features in deep neural networks and describe how transferred features can be affected by specialization and optimization difficulties [4]. The present experiment is much narrower: it copies parameters between two related regression models operating on the same synthetic task and training set. It is best described as a **warm-started model expansion**, not as a demonstration of general cross-task transfer learning.

### 2.3 Residual learning and boosting

Residual learning constructs functions that learn a correction relative to an earlier representation or signal; He et al. formulate residual functions in deep networks [3]. Gradient boosting builds an additive model in stages by fitting new components to improve an existing model [2]. The present experiment does not implement either a ResNet block or gradient boosting. It jointly optimizes the expanded model's linear and quadratic coefficients after copying the first model's linear coefficients.

### 2.4 Stacking

Stacked generalization uses predictions from one or more base learners as inputs to a second-level learner [1]. No such prediction-level meta-model is implemented here. The second model does not receive the first model's predictions as an explicit separate input; it receives copied parameter values and uses the same scaled input variable.

These distinctions matter. The current experiment establishes only that this particular initialization-and-expansion procedure runs and produces the reported synthetic fit. Whether the initialization itself helps, whether prediction transfer helps, and whether multi-stage inheritance scales to neural networks remain open questions.

## 3. Experimental method

### 3.1 Synthetic data

Observations are generated deterministically from:

\[
y(x)=3x+5+2x^2.
\]

The training inputs are \(x\in\{1,2,\ldots,8\}\). The test inputs are \(x\in\{9,10\}\). The test observations are not used during gradient-descent training.

For numerical convenience, the input is scaled as:

\[
t=\frac{x}{10}.
\]

The outputs are not otherwise transformed. Because the data are generated by a known formula, this is a controlled synthetic demonstration rather than a real-world dataset evaluation.

### 3.2 Model 1: linear baseline

The first model is:

\[
\hat y_1(t)=u_1t+b_1.
\]

It is initialized with \(u_1=0\), \(b_1=0\), and trained using full-batch gradient descent to minimize mean squared error:

\[
L_1=\frac{1}{n}\sum_{i=1}^{n}(u_1t_i+b_1-y_i)^2.
\]

The implementation uses learning rate \(0.05\) and 20,000 epochs.

### 3.3 Model 2: warm-started quadratic expansion

The second model adds a quadratic feature:

\[
\hat y_2(t)=u_2t+b_2+a_2t^2.
\]

Its initialization is copied from Model 1:

\[
(u_2^{(0)},b_2^{(0)},a_2^{(0)})=(u_1,b_1,0).
\]

All three parameters are then trainable. Model 2 is optimized on the same eight training observations, using full-batch gradient descent, learning rate \(0.05\), and 40,000 epochs. The loss is:

\[
L_2=\frac{1}{n}\sum_{i=1}^{n}(u_2t_i+b_2+a_2t_i^2-y_i)^2.
\]

For each parameter, the update is the usual gradient-descent step:

\[
\theta\leftarrow\theta-\eta\nabla_{\theta}L_2.
\]

The implementation uses only the Python standard library. No external packages, random sampling, or stochastic initialization are involved.

### 3.4 Evaluation

Performance is reported as mean squared error:

\[
\operatorname{MSE}(y,\hat y)=\frac{1}{m}\sum_{j=1}^{m}(y_j-\hat y_j)^2.
\]

Training and test MSE are reported separately. The test set contains only two observations; its MSE is descriptive and must not be interpreted as a statistically reliable estimate of generalization performance.

## 4. Results

### 4.1 Learned parameters

The observed output from the supplied implementation is:

| Parameter | Model 1 | Model 2 after training |
|---|---:|---:|
| Scaled-input coefficient \(u\) | 210.000000 | 31.958686 |
| Intercept \(b\) | -25.000000 | 4.660255 |
| Quadratic coefficient \(a\) | Not present | 197.874322 |

In terms of the original input \(x\), Model 1 is approximately:

\[
\hat y_1(x)=21x-25.
\]

Model 2 is approximately:

\[
\hat y_2(x)=3.1959x+4.6603+1.9787x^2.
\]

The generating function was \(3x+5+2x^2\). The Model 2 coefficients are close to the generating coefficients, but they are not exact because gradient descent is run for a finite number of epochs.

### 4.2 Predictions

| Split | \(x\) | True \(y\) | Model 1 | Model 2 |
|---|---:|---:|---:|---:|
| Train | 1 | 10 | -4.000 | 9.835 |
| Train | 2 | 19 | 17.000 | 18.967 |
| Train | 3 | 32 | 38.000 | 32.057 |
| Train | 4 | 49 | 59.000 | 49.104 |
| Train | 5 | 70 | 80.000 | 70.108 |
| Train | 6 | 95 | 101.000 | 95.070 |
| Train | 7 | 124 | 122.000 | 123.990 |
| Train | 8 | 157 | 143.000 | 156.867 |
| Test | 9 | 194 | 164.000 | 193.701 |
| Test | 10 | 235 | 185.000 | 234.493 |

### 4.3 Mean squared error

| Model | Training MSE | Test MSE |
|---|---:|---:|
| Model 1: linear baseline | 84.00000000 | 1700.00000000 |
| Model 2: warm-started quadratic expansion | 0.00959806 | 0.17301106 |

For this generated dataset and this two-point test split, the expanded quadratic model has much lower error than the linear model. The comparison changes both model capacity and initialization, so it cannot show that parameter inheritance caused the reduction.

## 5. Discussion

The experiment demonstrates three limited facts:

1. The linear model cannot represent the quadratic generating relationship exactly.
2. A quadratic feature allows the second model to represent that relationship much more closely.
3. The second model can be initialized with the first model's learned linear parameters and subsequently optimize those parameters together with the new quadratic coefficient.

The result should not be interpreted as evidence that inheritance is better than training the same quadratic model from scratch. That causal question requires a controlled comparison in which the model architecture, data, optimizer, learning-rate schedule, number of updates, and evaluation procedure are held constant, while only the initialization strategy changes.

The experiment also does not test the user's original prediction-transfer hypothesis in its strict form. Model 1's predictions are printed and evaluated, but they are not supplied as a separate feature to a second-level model. A future prediction-transfer experiment should define that pathway explicitly and guard against data leakage, for example by generating out-of-fold predictions when a stacked model is trained.

## 6. Limitations

- The dataset is synthetic and generated from a formula known in advance.
- The quadratic feature \(t^2\) is manually supplied; feature discovery is not tested.
- There are eight training samples and only two test samples.
- There is no observation noise, distribution shift, or missing data.
- There is no repeated-seed or repeated-sample analysis.
- The second model has greater representational capacity than the first model.
- No same-architecture, from-scratch quadratic baseline is included.
- No frozen-parameter ablation is included.
- The experiment concerns scalar regression, not neural networks, Transformers, or language models.
- The implementation uses fixed hyperparameters and does not report a hyperparameter search.

## 7. Next experiments required

A stronger study should compare the following variants under matched conditions:

1. **Quadratic from scratch:** the same quadratic model initialized independently (for example, all coefficients zero).
2. **Quadratic warm-start:** the current parameter-inheritance initialization.
3. **Frozen inherited parameters:** keep the inherited linear coefficients fixed and train only the newly added coefficient.
4. **Prediction transfer:** supply the first model's predictions as an explicit input to a second-stage learner, using leakage-safe predictions.
5. **Residual correction:** train a correction component on residuals and compare it with joint optimization.
6. **Multiple stages:** test whether additional model stages help, saturate, or degrade performance.

The next study should use multiple function families, multiple training-set sizes, several noise levels, repeated seeds or repeated generated datasets, and larger hold-out sets. It should report means and variability, not a single run. The main outcome should be the difference attributable to the initialization or transfer mechanism, not merely the benefit of adding a quadratic feature.

## 8. Conclusion

This research note documents a small, reproducible example of a quadratic regression model initialized from a previously trained linear model. The expanded model closely fits a known synthetic quadratic function and substantially reduces error relative to the linear baseline on the specific data split. Because the model class also changes, the experiment does not establish that parameter inheritance itself provides an advantage. Controlled ablation experiments are required before making such a claim. The code and exact configuration are included to support reproduction and extension.

## Reproducibility and availability

The accompanying file `model_zero_deney01.py` reproduces the experiment using Python 3.9 or later and the standard library only:

```bash
python model_zero_deney01.py
```

The exact console output is stored in `RESULTS.txt`. The source code and this note are versioned together. The author and release metadata are recorded in `CITATION.cff`; this note is released as v0.1.0.

## AI assistance disclosure

A generative AI assistant was used to help structure this research note, draft explanatory text, and prepare the experiment code. The named human author should independently review the methods, code, references, reported results, and final wording and take responsibility for the published version. This statement should be adjusted to match the actual disclosure requirements of the chosen venue.

## Author declarations — complete before submission

- **Author name and affiliation:** Hakan Diler, independent researcher
- **Funding:** None.
- **Competing interests:** None.
- **Ethics / human or animal data:** Not applicable to this synthetic, non-human dataset experiment.
- **Final author approval:** Approved by the author for public release v0.1.0.

## References

[1] D. H. Wolpert, “Stacked generalization,” *Neural Networks*, vol. 5, no. 2, pp. 241–259, 1992. https://doi.org/10.1016/S0893-6080(05)80023-1

[2] J. H. Friedman, “Greedy function approximation: A gradient boosting machine,” *The Annals of Statistics*, vol. 29, no. 5, pp. 1189–1232, 2001. https://doi.org/10.1214/aos/1013203451

[3] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pp. 770–778, 2016. https://doi.org/10.1109/CVPR.2016.90

[4] J. Yosinski, J. Clune, Y. Bengio, and H. Lipson, “How transferable are features in deep neural networks?” in *Advances in Neural Information Processing Systems 27*, 2014. https://proceedings.neurips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html
