import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompt import *

load_dotenv()
api_key = os.environ.get("BACKUP_KEY")
client = genai.Client(api_key=api_key)

def main():

    

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(model='gemini-2.5-flash',contents=messages, 
                                              config=types.GenerateContentConfig(
                                                  tools=[available_functions],                                                  
                                                  system_instruction=system_prompt, temperature=0))
    Promt_tokens = response.usage_metadata.prompt_token_count
    Response_tokens = response.usage_metadata.candidates_token_count
    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {Promt_tokens}")
        print(f"Response tokens: {Response_tokens}")

    if response.function_calls:
        for call in response.function_calls:
            func_call_result = call_function(call, verbose=True)
            print(f"-> {func_call_result.parts[0].function_response.response}")
    else:
        print(f"Response:\n{response.text}")


if __name__ == "__main__":
    main()
