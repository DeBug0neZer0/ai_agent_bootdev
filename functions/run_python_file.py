import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        # 1. Path Safety Sandbox Check
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        # 2. File and Type Check Boundary Constraints
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
            
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
            
        # 3. Assemble Subprocess Execution Commands
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
            
        # 4. Trigger Shell Subprocess Execution with Time Boundaries
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        # 5. Formulate String Response for LLM Interpretation
        output_parts = []
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
            
        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")
                
        return "\n".join(output_parts)
        
    except Exception as e:
        return f"Error: executing Python file: {e}"