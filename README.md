# MedPrime | Exploring bias in medicine reviews

Two sets of reviews can have the same average rating but tell different stories when popular reviews carry more weight. This educational project explores that difference using Python, review sentiment and weighted averages.

**Educational use only.** Reviewer opinions and helpfulness votes do not establish safety or clinical effectiveness. Do not use the original notebook outputs to diagnose a condition or choose a treatment.

## Try the example

From the repository root, run these commands with Python 3.11. The [demo](review_demo.py) uses fictional ratings and requires no downloads, credentials or third-party packages.

```sh
python review_demo.py
python review_demo.py --first-votes 9
```

| Sample | Ratings | Helpful votes | Mean | Vote-weighted mean |
| --- | --- | --- | ---: | ---: |
| A | 9, 5, 7 | 1, 3, 0 | 7 | 6 |
| B | 6, 8, 7 | 1, 1, 2 | 7 | 7 |

The second command changes only the votes on the first review of A. Its weighted mean rises to 8 while its ordinary mean stays at 7. No reviewer changed their rating. A zero-vote review contributes to the ordinary mean only. If every vote count is zero, the weighted mean is undefined.

## Original notebook experiments

- [Main notebook](MedPrime_drug_recommendation_system.ipynb) explores symptom classification and review processing.
- [Review analysis](MadFiles/Drug_Recommendation_WeightedAvg.ipynb) uses VADER sentiment scores and groups ratings by condition and medicine. Filtering out negative and neutral reviews can bias the result.
- [Additional notebooks](MadFiles) cover data preparation, merging and scoring.

The notebooks reference external Google Drive datasets and intermediate CSV files that are missing from this checkout. Their saved outputs are historical. The standalone example illustrates weighting only and does not reproduce the full pipeline.
