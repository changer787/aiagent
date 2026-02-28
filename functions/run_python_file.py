import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with arguments in string format in a specified directory relative to the working directory...",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File name path ..."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Items in args",
                ),
                description="Arguments for the function ..."
            )
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    wdir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(wdir, file_path))
    valid_target_dir = os.path.commonpath([wdir, target_dir]) == wdir
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_dir):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_dir.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    command = ["python", target_dir]
    if args:
        command.extend(args)
    try:
        sub_out = subprocess.run(command, capture_output=True, text=True, timeout=30)
        out_string = ''
        if sub_out.returncode:
            out_string += f"Process exited with code {sub_out.returncode}" 
        if not sub_out.stdout and not sub_out.stderr:
            out_string += f"\nNo output produced"
        else:
            if sub_out.stdout:
                out_string += f"\nSTDOUT: {sub_out.stdout}"
            if sub_out.stderr:
                out_string += f"\nSTDERR: {sub_out.stderr}"
        return out_string
    except Exception as e:
        return f"Error: executing Python file {e}"