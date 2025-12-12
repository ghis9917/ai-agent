import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        relative_path = os.path.join(working_directory, directory)
        absolute_path = os.path.abspath(relative_path)

        if not absolute_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(relative_path):
            return f'Error: "{directory}" is not a directory'

        files = os.listdir(relative_path)
        res = ""
        for f in files:
            res += f"- {f}: file_size={os.path.getsize(f"{relative_path}/{f}")} bytes, is_dir={os.path.isdir(f"{relative_path}/{f}")}\n"
        return res.rstrip("\n")

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)