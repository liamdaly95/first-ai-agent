import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def generate_content(client: genai.Client, messages, verbose):
    response = client.models.generate_content(
        model = "gemini-2.5-flash", 
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0)
        )
    usage = response.usage_metadata
    if not usage:
        raise RuntimeError("cannot access response metadata likely due to failed API request")
    if verbose:
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")
    for candidate in response.candidates:
        messages.append(candidate.content)
    if response.function_calls:
        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose)
            if len(function_call_result.parts) == 0:
                raise Exception(f"Error: no parts returned from function_call")
            function_response = function_call_result.parts[0].function_response
            if not function_response:
                raise Exception(f"Error: no function_response returned")
            if not function_response.response:
                raise Exception(f"Error: no response returned")
            function_results.append(function_call_result.parts[0])
            if verbose:
                print(f"-> {function_response.response}")
        messages.append(types.Content(role="user", parts=function_results))
        return False
    else:
        print("Response:")
        print(response.text)
        return True

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("missing gemini api key")
    
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="gemini")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        complete = generate_content(client, messages, args.verbose)
        if complete:
            return
    print(f"Error: max number of iterations reached")
    sys.exit(1)


if __name__ == "__main__":
    main()
