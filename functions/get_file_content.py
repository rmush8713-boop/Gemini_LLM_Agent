import os
from google.genai import types

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Show content of the file in a specified directory relative to the working directory, providing file content in text output, limiting to sertain amount of max characters",
    parameters=types.Schema(type=types.Type.OBJECT, 
                            properties={"file_path": types.Schema(
                                type=types.Type.STRING, 
                                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
),},),)



def get_file_content(working_directory, file_path):


    try:
        abs_path = os.path.abspath(working_directory)
        abs_target = os.path.abspath(os.path.join(abs_path, file_path))
        if os.path.commonpath([abs_path, abs_target]) != abs_path:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(abs_target) != True:
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        
        MAX_CHARS = 10000
        content = open(abs_target).read(MAX_CHARS)
        if len(open(abs_target, 'r').read(MAX_CHARS + 1)) > len(content):
            return (f'{content}\n....File "{file_path}" truncated at {MAX_CHARS} characters')
        else:
            return content
    except Exception as e:
        return e