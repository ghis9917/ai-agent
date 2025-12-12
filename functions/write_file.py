import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        relative_file_path = os.path.join(working_directory, file_path)
        absolute_wd_path = os.path.abspath(working_directory)
        absolute_file_path = os.path.abspath(relative_file_path)
        
        if not absolute_file_path.startswith(absolute_wd_path):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(absolute_file_path):
            try:
                os.makedirs(os.path.dirname(absolute_file_path), exist_ok=True)
            except Exception as e:
                return f"Error: creating directory: {e}"

        if os.path.exists(absolute_file_path) and os.path.isdir(absolute_file_path):
            return f'Error: "{file_path}" is a directory, not a file'
    
        with open(absolute_file_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite the content of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file of which the content should be overwritten, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that should be written on the specified file.",
            ),
        },
    ),
)