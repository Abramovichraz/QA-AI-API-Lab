"""Small CLI client for the local QA AI answer API."""

import time

import requests


API_URL = "http://localhost:8000/api/v1/answer"


def ask_question() -> None:
    print("\nAI Question Asker (type 'quit' to exit)")
    print("=======================================")
    print("Server URL:", API_URL)

    while True:
        try:
            question = input("\nAsk a question: ").strip()

            if question.lower() in {"quit", "exit", "q"}:
                print("Goodbye.")
                break

            if not question:
                continue

            print("Thinking...", end="\r")

            try:
                start_time = time.time()
                response = requests.post(API_URL, json={"question": question}, timeout=60)
                response.raise_for_status()
                data = response.json()
                elapsed = time.time() - start_time

                answer = data.get("answer", "No answer provided.")
                source = data.get("source", "unknown")

                print(" " * 20, end="\r")
                print(f"Answer ({source.upper()}, {elapsed:.2f}s):")
                print("-" * 60)
                print(answer)
                print("-" * 60)

            except requests.RequestException as error:
                print(f"\nError contacting API: {error}")
                print("Start the API with: uvicorn app.api_server:app --reload")

        except KeyboardInterrupt:
            print("\nGoodbye.")
            break


if __name__ == "__main__":
    ask_question()
