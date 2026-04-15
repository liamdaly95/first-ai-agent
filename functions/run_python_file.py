import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(wd_abs, file_path))
        valid_target_file = os.path.commonpath([wd_abs, target_file]) == wd_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)
        res = subprocess.run(command, capture_output=True, text=True, timeout=30)
        res_str = ""
        if res.returncode != 0:
            res_str += f"Process exited with code {res.returncode}"
        if res.stdout:
            res_str += f"\nSTDOUT: {res.stdout}" if res_str else f"STDOUT: {res.stdout}"
        if res.stderr:
            res_str += f"\nSTDERR: {res.stderr}" if res_str else f"STDERR: {res.stderr}"
        if not res.stdout and not res.stderr:
            res_str += f"\nNo output produced" if res_str else f"No output produced"
        return res_str
    except Exception as e:
        print(f"Error: executing Python file {e}")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file found in the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the python file to be run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Arguments to be passed into the functions of the python file"
            )
        },
    ),
)