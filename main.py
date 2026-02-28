import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import warnings
warnings.filterwarnings(
    "ignore",
    message="UNEXPECTED_TOOL_CALL is not a valid FinishReason",
)

api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API key not found")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API key not found")

from google import genai
from google.genai import types
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

#response = client.models.generate_content(
#    model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
for _ in range(20):
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,
        config=types.GenerateContentConfig(
        tools=[available_functions],
        tool_config=types.ToolConfig(
            function_calling_config=types.FunctionCallingConfig(
                mode=types.FunctionCallingConfigMode.AUTO
            )
        ),
        system_instruction=system_prompt,
        )
    )
    if response.candidates is not None:
        for c in response.candidates:
            messages.append(c.content)
    if response.usage_metadata is not None:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        #print(f"Response:\n{response.text}")
        function_call_results = []
        print(response.function_calls)
        if response.function_calls:
            for f in response.function_calls:
                function_call_result = call_function(f, verbose=args.verbose)
                if function_call_result.parts is None:
                    raise Exception("Call function does not have any parts")
                else:
                    if function_call_result.parts[0].function_response is None:
                        raise Exception("Function response is None")
                    else:
                        if function_call_result.parts[0].function_response.response is None:
                            raise Exception("Function response response is None")
                        else:
                            function_call_results.append(function_call_result.parts[0])
                            if args.verbose:
                                print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_call_results))
        else:
            if response.text:
                print(response.text)
                break
if not response.text:
    raise Exception("Could not find an answer in the allotted time.")
    sys.exit(1)
#else:
#    raise RuntimeError("Usage metadata is empty")

