
import re


def extract_numeric_claims(text):

    pattern = r"\b\d+\s*(?:days?|months?|years?|GB|MB)\b"

    claims = re.findall(pattern, text, re.IGNORECASE)

    return [claim.lower() for claim in claims]


def find_unsupported_claims(answer, retrieved_context):

    context = " ".join(retrieved_context).lower()

    answer_claims = extract_numeric_claims(answer)

    unsupported_claims = []

    for claim in answer_claims:

        if claim not in context:
            unsupported_claims.append(claim)

    return unsupported_claims
