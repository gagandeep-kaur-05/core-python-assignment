#6. feedback_analysis.py

def calculate_positive_feedback(ratings):
    if not ratings:
        return 0

    positive = [rating for rating in ratings if rating >= 4]
    percentage = (len(positive) / len(ratings)) * 100
    return round(percentage, 2)


if __name__ == "__main__":
    ratings = [5, 4, 3, 5, 2, 4, 1, 5]

    result = calculate_positive_feedback(ratings)

    print(f"Positive Feedback: {result}%")
