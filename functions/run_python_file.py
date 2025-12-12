import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        relative_file_path = os.path.join(working_directory, file_path)
        absolute_wd_path = os.path.abspath(working_directory)
        absolute_file_path = os.path.abspath(relative_file_path)
        
        if not absolute_file_path.startswith(absolute_wd_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(absolute_file_path):
            return f'Error: File "{file_path}" not found.'

        if not absolute_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        args = ["python3", absolute_file_path] + args
        completed_process = subprocess.run(
            args,
            cwd=absolute_wd_path,
            capture_output=True,
            text=True,
            timeout=30
        )

        if completed_process.stdout is None and completed_process.stderr is None:
            return f"No output produced"

        if not completed_process.returncode is None:
            return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}\nProcess exited with code {completed_process.returncode}"

        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the specified python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to be executed, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="The list of arguments to be passed in the execution of the python file. Set by default to an empty list.",
            ),
        },
    ),
)