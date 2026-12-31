# Part 5 - Each row contains correct answers, total answers and threshold.
scores = [
    ("18", "20", "0.8"),
    ("8", "10", "0.8"),
    ("3", "5", "0.8")
]

for correct_answers, total_answers, threshold in scores:
    correct = int(correct_answers)
    total = int(total_answers)
    threshold = float(threshold)

    accuracy = correct / total
    meets_threshold = accuracy >= threshold

    print("Correct:", correct, "Total:", total, "Threshold:", threshold)
    print("Accuracy (%):", accuracy * 100)
    print("Meets threshold:", meets_threshold)
    print()