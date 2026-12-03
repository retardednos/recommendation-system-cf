# Collaborative Filtering Recommendation System

## Compact scope
40 users, 24 fictional movies and 480 explicit integer ratings from 1 to 5. Each user rates 12 distinct movies: eight train, two validation, two test, ordered by time. Movie metadata contains no outcome labels. This is not MovieLens.

## Tasks
1. Build a sparse user/movie matrix from training ratings only; missing means unknown, not a zero rating. Report sparsity.
2. Compare supplied shrunk item-mean baseline with user-user and item-item cosine similarity. Use co-rated/mean-centered treatment with explicit minimum overlap and fallback rules.
3. Fit matrix factorization (SGD with user/item biases or an appropriate library). Do not fill missing entries with zeros and call direct SVD an unbiased recommender. Fit/tune on training/validation only.
4. Report rating RMSE/MAE and cold-start counts. Ranking evaluation: among validation or test candidate movies rated by each user in that split, rank by predicted score; relevance is rating>=4. Use k<=candidate count (two here), not top-10 on two candidates. Report precision/recall and users without relevant items. These are observed-candidate metrics, not proof unseen movies are disliked.
5. For a demo, rank the whole catalogue excluding all training-seen movies, optionally excluding validation-seen movies after refitting. Never use test ratings for ranking features.

## Limits
Compact synthetic taste data is intentionally denser than a real catalogue. Item cold starts may occur and need a global-mean fallback. No images, copyrighted film synopses, real personal histories or production scale is bundled.
## Dataset substitution
This pack uses original synthetic teaching data instead of the named external dataset in the project brief. It supports a compact learning exercise, not the original dataset's scale or empirical claims. Optional model packages may require internet to install. No model weights or real user records are bundled.


## Setup and submission
Extract the ZIP. Python 3.10+ is sufficient for `python baseline.py`, which produces predictions and evaluation metrics locally. Starter code is intentionally a baseline: complete the modeling and analysis tasks yourself. Optional packages: `python -m pip install -r requirements.txt`. Submit runnable code/notebook, prediction CSV, validation/test metrics and a short error analysis. No cloud account, paid API or instructor files are needed.

All records are synthetic educational examples. The compact data supports baseline exercises, not production validation, claimed ROI or large-model training. Original data/code/text are released under CC0 1.0; dependencies retain their own licenses.
