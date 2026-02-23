import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompt import *
import sys



def main():

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("BACKUP_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    for _ in range(5):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print(f"Final response:\n{final_response}")
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")
    print("Maximum iterations has been")
    sys.exit(1)

def generate_content(client, messages, verbose):

    response = client.models.generate_content(model='gemini-2.5-flash',contents=messages, 
                                              config=types.GenerateContentConfig(
                                                  tools=[available_functions],                                                  
                                                  system_instruction=system_prompt, temperature=0))

    

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not response.function_calls:
        return response.text

    function_response = []
    if response.function_calls:
        for call in response.function_calls:
            func_call_result = call_function(call, verbose=True)
            print(f"-> {func_call_result.parts[0].function_response.response}")
            function_response.append(func_call_result.parts[0])
    else:
        print(f"Response:\n{response.text}")
    messages.append(types.Content(role="user", parts=function_response))


if __name__ == "__main__":
    main()
