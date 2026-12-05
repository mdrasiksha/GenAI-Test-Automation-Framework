
def validate_keywords(response, expected_keywords):

    response = response.lower()

    matched_keywords = []
    missing_keywords = []

    for keyword in expected_keywords:

        if keyword.lower() in response:
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    return matched_keywords, missing_keywords



response = "Arun has 50 GB data remaining"

print("5 GB" in response)
print("5" in response)