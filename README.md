# MedPrime

[Open the Streamlit demo](https://medprime-imkrish.streamlit.app/)

How much information is there in 9,720 catalogue rows? After ignoring capitalisation and extra spaces, I counted **290 distinct descriptions**. Eighteen of those descriptions appear under more than one source category.

The [Streamlit app](app.py) lets you check these patterns in [medicine.csv](MadFiles/medicine.csv). Some name fields contain several products together, so a row is not necessarily one product. Shared wording is not evidence that two medicines are interchangeable. This is a data exploration project, not a treatment guide.

## Run locally

From the repository root with Python 3.11, run

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Try selecting **Acne** with an empty search. There are 204 rows. Select one to see other entries that share the same description, including entries outside the current filter. The app keeps punctuation and spelling intact when it groups text.

The table hides stray Â characters in descriptions and marks possible boundaries between joined names. Grouping uses the original text. Select a row to see the raw fields.

## Review sentiment

Choose **Review sentiment** in the Streamlit sidebar. VADER scores the wording of eight fictional comments. Compare those scores with the ratings. A negative comment about waiting can sit beside a high rating. The examples demonstrate the method, not its accuracy.

For local academic research only, see [Druglib on UCI](https://archive.ics.uci.edu/dataset/461/drug+review+dataset+druglib+com). Read the usage notes first. Keep the extracted TSV outside this checkout. To run locally in PowerShell, replace the example path with your own.

```powershell
$env:MEDPRIME_DRUGLIB_TSV = "C:\research\drugLibTest_raw.tsv"
python -m streamlit run app.py
```

Enable the local data checkbox on the review page. It uses only `commentsReview` and `rating`. Do not configure this variable in a public deployment or redistribute review records. No review is joined to the catalogue.

Reference: Gräßer et al. (2018), Drug Reviews (Druglib.com), UCI Machine Learning Repository, [doi:10.24432/C55G6J](https://doi.org/10.24432/C55G6J).

## Earlier work

The [original notebook](MedPrime_drug_recommendation_system.ipynb) and [supporting notebooks](MadFiles) explored symptom classification, sentiment and review weighting. They reference external Google Drive files. The catalogue here has no patient reviews, ratings or helpfulness votes.

Run `python review_demo.py` and then `python review_demo.py --first-votes 9` for a separate example using fictional ratings. The ordinary mean stays at 7 while the weighted mean for Sample A changes from 6 to 8.


## Browser checks

On each push, GitHub Actions starts Streamlit and exercises the demo in Chrome at 1440 and 390 pixels. Open the run under Actions and download **browser-previews** for the screenshots (retained for seven days). They use the bundled demo, never your local files.
