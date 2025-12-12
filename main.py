import os
import argparse

from google import genai
from google.genai import types
from dotenv import load_dotenv
from prompts import system_prompt

from functions.config import MAX_ITER

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI API KEY not found")

client = genai.Client(api_key=api_key)
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ],
)

def generate(messages, verbose):

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        ),
    )

    if verbose:
        print(f"User prompt: {args.user_prompt}")
        print("Prompt tokens:", res.usage_metadata.prompt_token_count)
        print("Response tokens:", res.usage_metadata.candidates_token_count)

    results = []

    if res.function_calls is None and not res.text is None:
        print(res.text)
        return res.text

    for fc in res.function_calls:
        res = call_function(fc, args.verbose)
        if res.parts[0].function_response.response is None:
            raise Exception(f"The execution of {fc.name} did not return a response")
        
        results.append(res.parts[0])
        print(f"-> {res.parts[0].function_response.response}")

    return results

for i in range(MAX_ITER):
    updated_context = generate(messages, args.verbose)
    if type(updated_context) == str:
        break
    
    messages += [types.Content(
        role="user", 
        parts=updated_context
    )]

