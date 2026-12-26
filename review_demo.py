"""Compare review summaries using fictional records. Python 3.11, no dependencies."""
from argparse import ArgumentParser
from statistics import mean

# Each row is a rating out of 10 and the number of helpful votes.
REVIEWS = {
    "Sample A": [(9, 1), (5, 3), (7, 0)],
    "Sample B": [(6, 1), (8, 1), (7, 2)],
}


def summarize(rows):
    ordinary = mean(score for score, _ in rows)
    votes = sum(count for _, count in rows)
    weighted = sum(score * count for score, count in rows) / votes if votes else None
    return ordinary, weighted


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--first-votes", type=int, default=1,
                        help="Helpful votes for the first review of Sample A")
    args = parser.parse_args()
    if args.first_votes < 0:
        parser.error("Votes must be nonnegative")
    assert summarize(REVIEWS["Sample A"]) == (7, 6)
    assert summarize(REVIEWS["Sample B"]) == (7, 7)
    assert summarize([(5, 0)]) == (5, None)
    print("Fictional data | Ratings out of 10")
    for label, rows in REVIEWS.items():
        if label == "Sample A":
            rows = [(9, args.first_votes), *rows[1:]]
        simple, weighted = summarize(rows)
        value = "undefined" if weighted is None else f"{weighted:.2f}"
        print(f"{label} | Mean {simple:.2f} | Vote-weighted mean {value}")
