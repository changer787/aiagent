import os
from google import genai
from google.genai import types
MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads out text data up to a maximum MAX_CHARS from files in a specified directory relative to the working directory...",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path ...",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File name path ..."
            )
        },
        required=["directory", "file_path"],
    ),
)

def get_file_content(working_directory, file_path):
    wdir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(wdir, file_path))
    valid_target_dir = os.path.commonpath([wdir, target_dir]) == wdir
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path} as it is outside the permitted working directory'
    elif not os.path.isfile(target_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    else:
        try:
            with open(target_dir, "r") as f:
                file_str = f.read(MAX_CHARS)
                if f.read(1):
                    file_str += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_str
        except:
            return f'Error: Reading of file {file_path} failed.'