import os
from google import genai
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes out content to a file path in a specified directory relative to the working directory...",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path ...",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File name path ..."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to place in file ..."
            )
        },
        required=["working_directory", "file_path", "content"],
    ),
)

def write_file(working_directory, file_path, content):
    wdir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(wdir, file_path))
    valid_target_dir = os.path.commonpath([wdir, target_dir]) == wdir

    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path} as it is a directory'
    try:
        os.makedirs(os.path.dirname(target_dir) ,exist_ok=True)
        with open(target_dir, 'w') as out:
            out.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except:
        return f'Error: Could not write out file at {file_path}'