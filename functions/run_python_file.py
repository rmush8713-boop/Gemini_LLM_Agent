import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file in a specified directory relative to the working directory",
    parameters=types.Schema(type=types.Type.OBJECT, 
                            properties={"file_path": types.Schema(
                                type=types.Type.STRING, 
                                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
),},),)



def run_python_file(working_directory, file_path, args=None):
    try:
        abs_path = os.path.abspath(working_directory)
        abs_target = os.path.abspath(os.path.join(abs_path, file_path))

        if os.path.commonpath([abs_path, abs_target]) != abs_path:
             raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(abs_target) != True:
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not abs_target.endswith("py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')
        
        command = ["python3", abs_target]
        output = []
        if args != None:
            command.extend(args)
        CompletedProcess = subprocess.run(command, cwd=abs_path, capture_output=True, text=True, timeout=30)
            
        if CompletedProcess.returncode != 0:
            output.append(f"Process exited with code {CompletedProcess.returncode}")

        if not CompletedProcess.stderr and not CompletedProcess.stdout:
            return "No output produced"
            
        if CompletedProcess.stdout:
            output.append(f"STDOUT:\n {CompletedProcess.stdout}")

        if CompletedProcess.stderr:
            output.append(f"STDERR:\n {CompletedProcess.stderr}")
        
        return "\n".join(output)
    except Exception as e:
        return f"STDERR: {e}"