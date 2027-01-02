# MedPrime

[Open the catalogue](https://medprime-imkrish.streamlit.app/)

MedPrime started with a question about the [source CSV](MadFiles/medicine.csv). How often do different entries use exactly the same description?

I counted 9,720 rows and 290 distinct descriptions after ignoring case and extra spaces. Of those descriptions, 18 appear in more than one category. Some rows list several products together, so the row count alone cannot tell us how many products there are.

## Try it

1. Open **Medicine catalogue**, choose **Acne** and leave the search box empty. You should see 204 rows.
2. Pick a row to see which other entries share its description. The app checks the entire catalogue, including other categories.
3. Expand **Original CSV entry** to see what changed for display. The table hides stray `Â` characters and marks possible breaks between joined names. The matching code keeps the original spelling and punctuation.

This is an educational data project. Shared descriptions do not establish that medicines are interchangeable. The app makes no treatment recommendations.

## Run locally

With Python 3.11, run these commands from the project folder.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Why a high rating can sound negative

In **Review sentiment**, one fictional reviewer gives a 9/10 rating but complains about the wait. VADER picks up the complaint. The page compares ratings with the wording of eight sample comments. This small set illustrates disagreements between the two measures.

### Optional research data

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

The [Actions runs](https://github.com/KrishnaShukla15/MedPrime-medicine-recommender/actions) include desktop and mobile screenshots of the bundled examples in `browser-previews`.
