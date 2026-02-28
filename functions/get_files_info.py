import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory...",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path ...",
            ),
        },
        required=["directory"],
    ),
)

def get_files_info(working_directory, directory='.'):
    wdir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(wdir, directory))
    valid_target_dir = os.path.commonpath([wdir, target_dir]) == wdir
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.exists(target_dir):
        return f'Error: "{directory}" is not a directory'
    else:
        dir_files = os.listdir(target_dir)
        out_str = ''
        for f in dir_files:
            try:
                is_dir = os.path.isdir(os.path.join(target_dir, f))
                fsize = os.path.getsize(os.path.join(target_dir, f))
                out_str += f"- {f}: file_size {fsize}, is_dir={is_dir}\n"
            except:
                return f"  Error: Could not access file correctly."
        return out_str
