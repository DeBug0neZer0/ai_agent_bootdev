import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # Resolve path boundaries
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        # Guardrails validation
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
            
        # 1. Read files and directories inside the target location
        items = os.listdir(target_dir)
        lines = []
        
        for item in items:
            # Construct full path to read correct file dimensions
            item_full_path = os.path.join(target_dir, item)
            
            # 2. Gather filesystem metadata metrics
            file_size = os.path.getsize(item_full_path)
            is_dir = os.path.isdir(item_full_path)
            
            # 3. Format row match strings
            lines.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
            
        # 4. Collapse rows cleanly separated by line breaks
        return "\n".join(lines)
        
    except Exception as e:
        return f"Error: {str(e)}"
    
    # call_function.py

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

available_functions = [
    schema_get_files_info,
]