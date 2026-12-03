# Data dictionary
CSV headers and representative values are shown below. IDs are join keys, not predictive features. Numeric zeros are observed zero, not missing data. Dates are ISO format; currency is fictional USD. Multi-value fields use |.

## movies
- `movie_id`: e.g. `M01`
- `title`: e.g. `Fictional Film 01`
- `genre`: e.g. `comedy`

## ratings
- `user_id`: e.g. `U01`
- `movie_id`: e.g. `M12`
- `rating`: e.g. `3`
- `rated_at`: e.g. `2025-01-01`
- `split`: e.g. `train`

See README for target, units, split and leakage rules.
