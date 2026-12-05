
import time
from utils.llm_client import ask_ollama


def test_llm_response_latency():

    prompt = "Explain API testing in two sentences."

    start_time = time.time()

    response = ask_ollama(prompt)

    end_time = time.time()

    response_time = end_time - start_time

    print("LLM Response:", response)
    print("Response Time:", round(response_time, 2), "seconds")

    assert response.strip(), "LLM returned an empty response"

    assert response_time < 30, (
        f"Response took too long: {response_time} seconds"
    )
