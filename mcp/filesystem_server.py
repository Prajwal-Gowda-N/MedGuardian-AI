import sys
import json
import os
from pathlib import Path
import filesystem_tools

# We will use the workspace path as the base directory by default, 
# or fall back to the parent of this file.
DEFAULT_BASE_DIR = str(Path(__file__).parent.parent.resolve())

def log_error(msg: str):
    """Logs internal server errors to stderr so they don't corrupt stdout JSON-RPC stream."""
    sys.stderr.write(f"[MCP Server Error] {msg}\n")
    sys.stderr.flush()

def main():
    base_dir = os.environ.get("MCP_BASE_DIR", DEFAULT_BASE_DIR)
    
    # Ensure base directory exists
    os.makedirs(base_dir, exist_ok=True)
    
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
                
            request = json.loads(line)
            method = request.get("method")
            req_id = request.get("id")
            
            if method == "initialize":
                # Handle initialization
                params = request.get("params", {})
                if "base_dir" in params:
                    base_dir = params["base_dir"]
                    os.makedirs(base_dir, exist_ok=True)
                    
                response = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {
                            "tools": {}
                        },
                        "serverInfo": {
                            "name": "MedGuardian-Filesystem-MCP",
                            "version": "1.0.0"
                        }
                    }
                }
                
            elif method == "tools/list":
                # List available tools
                response = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "tools": [
                            {
                                "name": "write_file",
                                "description": "Write text content to a file. Creates folders if needed.",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "path": {"type": "string", "description": "Relative path of file to write"},
                                        "content": {"type": "string", "description": "Text content of the file"}
                                    },
                                    "required": ["path", "content"]
                                }
                            },
                            {
                                "name": "read_file",
                                "description": "Read text content from a file.",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "path": {"type": "string", "description": "Relative path of file to read"}
                                    },
                                    "required": ["path"]
                                }
                            },
                            {
                                "name": "delete_file",
                                "description": "Delete a file or directory from the filesystem.",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "path": {"type": "string", "description": "Relative path of file/folder to delete"}
                                    },
                                    "required": ["path"]
                                }
                            },
                            {
                                "name": "list_directory",
                                "description": "List files in a directory.",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "path": {"type": "string", "description": "Relative path of directory to list"}
                                    },
                                    "required": ["path"]
                                }
                            }
                        ]
                    }
                }
                
            elif method == "tools/call":
                # Execute a tool
                params = request.get("params", {})
                tool_name = params.get("name")
                arguments = params.get("arguments", {})
                
                result_text = ""
                if tool_name == "write_file":
                    path = arguments.get("path")
                    content = arguments.get("content")
                    result_text = filesystem_tools.write_file(path, content, base_dir)
                elif tool_name == "read_file":
                    path = arguments.get("path")
                    result_text = filesystem_tools.read_file(path, base_dir)
                elif tool_name == "delete_file":
                    path = arguments.get("path")
                    result_text = filesystem_tools.delete_file(path, base_dir)
                elif tool_name == "list_directory":
                    path = arguments.get("path")
                    items = filesystem_tools.list_directory(path, base_dir)
                    result_text = json.dumps(items)
                else:
                    result_text = f"Error: Tool '{tool_name}' not found."
                
                response = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": result_text
                            }
                        ]
                    }
                }
                
            else:
                response = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {
                        "code": -32601,
                        "message": f"Method not found: {method}"
                    }
                }
                
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()
            
        except Exception as e:
            log_error(str(e))
            # Try responding with generic error if id is available
            try:
                err_resp = {
                    "jsonrpc": "2.0",
                    "error": {
                        "code": -32603,
                        "message": f"Internal error: {str(e)}"
                    }
                }
                sys.stdout.write(json.dumps(err_resp) + "\n")
                sys.stdout.flush()
            except:
                pass

if __name__ == "__main__":
    main()
