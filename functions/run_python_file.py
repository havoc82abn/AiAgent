import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        Complete_command = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        output_string = ""
        if Complete_command.returncode != 0:
            output_string += f"\nProcess exited with code {Complete_command.returncode}"
        if not Complete_command.stdout and not Complete_command.stderr:
            output_string += "\nNo output produced"
        if Complete_command.stdout:
            output_string += f"\nSTDOUT: {Complete_command.stdout}"
        if Complete_command.stderr:
            output_string += f"\nSTDERR: {Complete_command.stderr}"
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"



schema_run_python_file = {
        "type" : "function",
        "function": {
            "name": "run_python_file",
            "description": "Will run a python file (any file ending in .py).",
            "parameters": {
                "required": ["file_path"],
                "type": "object",
                "properties":{
                    "args": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                        "description": "The optional arguments for the python file.",
                    },
                    "file_path": {
                        "type": "string",
                        "description": "The file path for the python file that will be run.",
                    },
                },
            },
        },
    }

