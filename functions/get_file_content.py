import os
from .config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        relative_file_path = os.path.join(working_directory, file_path)
        absolute_wd_path = os.path.abspath(working_directory)
        absolute_file_path = os.path.abspath(relative_file_path)
        
        if not absolute_file_path.startswith(absolute_wd_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absolute_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(relative_file_path, "r") as f:
            file_content_string = f.read()
            if len(file_content_string) > MAX_CHARS:
                file_content_string = file_content_string[:MAX_CHARS] + f"[...File \"{file_path}\" truncated at 10000 characters]"
            return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieve the content of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file of which the content should be retrieved, relative to the working directory.",
            ),
        },
    ),
)