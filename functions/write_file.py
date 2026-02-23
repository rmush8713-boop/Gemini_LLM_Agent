import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write text in to file in a specified directory relative to the working directory",
    parameters=types.Schema(type=types.Type.OBJECT, 
                            properties={"directory": types.Schema(
                                type=types.Type.STRING, 
                                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
),},),)

def write_file(working_directory, file_path, content):
    try:

        abs_path = os.path.abspath(working_directory)
        abs_target = os.path.abspath(os.path.join(abs_path, file_path))
        parent_dir = os.path.dirname(abs_target)

        if os.path.commonpath([abs_path, abs_target]) != abs_path:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(abs_target):
             raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')

        os.makedirs(parent_dir, exist_ok=True)
        with open(abs_target, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return e