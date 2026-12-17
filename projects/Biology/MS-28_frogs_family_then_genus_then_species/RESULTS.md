# MS-28: Frogs: family, then genus, then species

Run 2026-12-13 08:28 (29.79 min). A chain of 3 steps; each step is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) with its own folder and RESULTS.md.

Paper to compare with: Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a hierarchical classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by species), whole groups on one side; the same items are test items in every step.
2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's choice and the best single model chosen on the training part.
3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on the whole training part (stacked generalisation, Wolpert 1992).
4. **Later steps.** Ordinary projects with these extra inputs.
5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, 1,000 resamples).
6. **Extra splits** (small data set). Steps 1-5 repeated on 10 more random splits (seeds 1-10), the whole chain each time; the one-split and the eleven-split answers are both recorded.

## Each step (CFA's choice passed on)

| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|---|---|
| [1. family](1_family/RESULTS.md) | 5,737 / 1,458 | accuracy | SVM (RBF kernel) (ASC) 0.9458 | WSCDS of lr+knn+svm+xgb 0.9417 | [-0.0082, +0.0000] | no gain shown | CFA ahead in 2 of 11; corrected t-test p = 0.272, no gain shown |
| [2. genus](2_genus/RESULTS.md) | 5,737 / 1,458 | accuracy | nearest neighbours (ASC) 0.9198 | WRCDS of knn+mlp 0.9328 | [+0.0075, +0.0192] | beat the best single model | CFA ahead in 11 of 11; corrected t-test p = 0.084, no gain shown |
| [3. species](3_species/RESULTS.md) | 5,737 / 1,458 | accuracy | nearest neighbours (ASC) 0.8937 | WRCDS of knn+mlp 0.9163 | [+0.0137, +0.0322] | beat the best single model | CFA ahead in 8 of 11; corrected t-test p = 0.800, no gain shown |

## End to end: the chain passing CFA's choice on against the chain passing the best single model on

| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|
| 1. family | WSCDS of lr+knn+svm+xgb 0.9417 | SVM (RBF kernel) (ASC) 0.9458 | [-0.0082, +0.0000] | no gain shown | CFA chain ahead in 2 of 11; corrected t-test p = 0.272, no gain shown |
| 2. genus | WRCDS of knn+mlp 0.9328 | nearest neighbours (ASC) 0.9067 | [+0.0158, +0.0364] | beat the best single model | CFA chain ahead in 6 of 11; corrected t-test p = 0.864, no gain shown |
| 3. species | WRCDS of knn+mlp 0.9163 | nearest neighbours (ASC) 0.8868 | [+0.0185, +0.0405] | beat the best single model | CFA chain ahead in 3 of 11; corrected t-test p = 0.768, no gain shown |

Step 1 is the same in both chains, so its end-to-end row repeats its own comparison.

## Notes

- 60 recordings; some genera and species have only 3 to 5, so a class can be missing from a training fold (the models then give it 0) or from the test part.
- Papers that split syllables at random report accuracies near 99%; splits by recording are much harder and not comparable with them (see BIO-08).
- Each step predicts its own level; the steps' answers are not forced to agree (a species may be predicted under another genus than the one step 2 chose).
