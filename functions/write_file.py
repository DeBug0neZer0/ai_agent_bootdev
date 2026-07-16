import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # 1. Path Safety Sandbox Check
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
            
        # 2. Prevent Overwriting Existing Folders
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
            
        # 3. Create Nested Subdirectories Automatically if Missing
        parent_dir = os.path.dirname(target_file)
        os.makedirs(parent_dir, exist_ok=True)
        
        # 4. Overwrite or Create the Target File
        with open(target_file, "w") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {str(e)}"