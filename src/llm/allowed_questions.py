ALLOWED_QUESTIONS = {
    "total_requests":
        "How many service requests are recorded?",

    "top_complaints":
        "What are the top 5 complaint types?",

    "borough_distribution":
        "How many requests come from each borough?",

    "request_status":
        "What is the distribution of request statuses?",

    "agency_distribution":
        "Which agencies receive the most requests?",

    "monthly_trends":
        "How many requests were created each month?",

    "noise_complaints":
        "How many noise-related complaints are recorded?",

    "open_requests":
        "How many requests are currently open?",

    "closed_requests":
        "How many requests are closed?",

    "complaint_by_borough":
        "Which complaint types are most common in each borough?"
}


if __name__ == "__main__":

    print("APPROVED CIVICLENS QUESTIONS")

    for number, (key, question) in enumerate(
        ALLOWED_QUESTIONS.items(), start=1
    ):
        print(f"{number}. {key}: {question}")