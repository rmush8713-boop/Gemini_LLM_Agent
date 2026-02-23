from google.genai import types
from functions.get_files_info import *
from functions.run_python_file import *
from functions.get_file_content import *
from functions.write_file import *

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""


available_functions = types.Tool(function_declarations=[schema_get_files_info, schema_run_python_file, schema_get_files_content, schema_write_file],)



def call_function(function_call, verbose=False):

    function_map = {
        "get_files_info" : get_files_info,
        "get_file_content": get_file_content,
        "write_file": write_file,
        "run_python_file": run_python_file,
    }

    function_name = function_call.name or ""
    if function_name not in function_map:
        return types.Content(role="tool", parts=[
            types.Part.from_function_response(name=function_name, response={"error": f"Unknown function: {function_name}"},)
        ],)

    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function = function_map[function_name]

    result = function(**args)

    return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_name,
            response={"result": result},
        )
    ],
)