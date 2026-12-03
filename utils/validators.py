
def validate_keywords(response, expected_keywords):

    response = response.lower()

    matched_keywords = []

    for keyword in expected_keywords:

        if keyword.lower() in response:
            matched_keywords.append(keyword)

    return matched_keywords
