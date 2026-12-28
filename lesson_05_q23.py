# Lesson 5 - Question 23: Top exam scores
# Yusuf Ahmad Ali
# Marked 91/100 (pass) - corrected version

text_results = input("Scores (separate with commas): ").strip()
if text_results == "":
    print("No scores entered.")
else:
    scores = []
    results = text_results.split(",")
    for result in results:
        score = int(result.strip())   # FIX: clean the piece, and convert it ONCE
        # input() and split() give text, e.g. " 105". Comparing text with a
        # number (" 105" >= 0) crashes with a TypeError, so convert it first.
        if score >= 0 and score <= 100:
            scores.append(score)
        else:
            # FIX: print the clean number, so there's only one space after "Skipped:"
            print(f"Skipped: {score} (must be 0 to 100)")
    if len(scores) == 0:
        print("No valid scores.")
    else:
        print(f"Valid scores: {len(scores)}")
        print("Top scores:")   # no f needed: nothing to fill in
        new_scores = sorted(scores, reverse=True)   # a new list; scores is unchanged
        for number, score in enumerate(new_scores[:3], start=1):
            print(f"{number}. {score}")
