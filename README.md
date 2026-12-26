# MedPrime

How much information is there in 9,720 catalogue rows? After ignoring capitalisation and extra spaces, I counted **290 distinct descriptions**. Eighteen of those descriptions appear under more than one source category.

The [Streamlit app](app.py) lets you check these patterns in [medicine.csv](MadFiles/medicine.csv). Some name fields contain several products together, so a row is not necessarily one product. Shared wording is not evidence that two medicines are interchangeable. This is a data exploration project, not a treatment guide.

## Run locally

From the repository root with Python 3.11, run

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Try selecting **Acne** with an empty search. There are 204 rows. Select one to see other entries that share the same description, including entries outside the current filter. The app keeps punctuation and spelling intact when it groups text.

## Earlier work

The [original notebook](MedPrime_drug_recommendation_system.ipynb) and [supporting notebooks](MadFiles) explored symptom classification, sentiment and review weighting. They reference external Google Drive files. The catalogue here has no patient reviews, ratings or helpfulness votes.

Run `python review_demo.py` and then `python review_demo.py --first-votes 9` for a separate example using fictional ratings. The ordinary mean stays at 7 while the weighted mean for Sample A changes from 6 to 8.
