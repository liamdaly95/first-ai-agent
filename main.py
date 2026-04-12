import os
from dotenv import load_dotenv
from google import genai
import argparse

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("missing gemini api key")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="gemini")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    response = client.models.generate_content(model = "gemini-2.5-flash", contents = args.user_prompt)
    usage = response.usage_metadata
    if not usage:
        raise RuntimeError("cannot access response metadata likely due to failed API request")
    print(f"Prompt tokens: {usage.prompt_token_count}")
    print(f"Response tokens: {usage.candidates_token_count}")
    print(response.text)

if __name__ == "__main__":
    main()
