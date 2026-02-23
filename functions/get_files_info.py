import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(type=types.Type.OBJECT, 
                            properties={"directory": types.Schema(
                                type=types.Type.STRING, 
                                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
),},),)


def get_files_info(working_directory, directory = "."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_t_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if valid_t_dir == False:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if os.path.isdir(target_dir) != True:
            raise Exception('Error: "{directory}" is not a directory')
        
        content_list = os.listdir(target_dir)
        file_info = []
        for cont in content_list:
            path = os.path.join(target_dir, cont)
            size = os.path.getsize(path)
            isdir = os.path.isdir(path)
            file_info.append(f"-{cont}, file_size={size}, is_dir={isdir}")
        return "\n".join(file_info)
        
    except Exception as e:
        return e

