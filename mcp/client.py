import subprocess
import json
import sys
import os
from pathlib import Path
from typing import Optional, List, Dict, Any

class MCPClient:
    def __init__(self, base_dir: Optional[str] = None):
        self.process: Optional[subprocess.Popen] = None
        self.next_id = 1
        
        # Determine the base directory
        if base_dir:
            self.base_dir = str(Path(base_dir).resolve())
        else:
            self.base_dir = str(Path(__file__).parent.parent.resolve() / "generated_reports")
            
        os.makedirs(self.base_dir, exist_ok=True)
        
    def start(self):
        """Starts the MCP server in a subprocess."""
        if self.process is not None:
            return
            
        server_path = Path(__file__).parent / "filesystem_server.py"
        env = os.environ.copy()
        env["MCP_BASE_DIR"] = self.base_dir
        
        # Start server subprocess using current python executable
        self.process = subprocess.Popen(
            [sys.executable, str(server_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,  # Line buffered
            env=env
        )
        
        # Perform handshake (initialize request)
        self._send_request("initialize", {"base_dir": self.base_dir})
        
    def stop(self):
        """Stops the MCP server subprocess."""
        if self.process:
            self.process.stdin.close()
            self.process.terminate()
            self.process.wait()
            self.process = None
            
    def _send_request(self, method: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Sends JSON-RPC request and returns response."""
        if not self.process:
            raise RuntimeError("MCP Client is not started. Call client.start() first.")
            
        req_id = self.next_id
        self.next_id += 1
        
        request = {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": method,
            "params": params
        }
        
        # Write request to stdin
        req_str = json.dumps(request) + "\n"
        self.process.stdin.write(req_str)
        self.process.stdin.flush()
        
        # Read response from stdout
        res_str = self.process.stdout.readline()
        if not res_str:
            # Check if process crashed and read stderr
            stderr_out = self.process.stderr.read()
            raise RuntimeError(f"MCP Server disconnected unexpectedly. Stderr: {stderr_out}")
            
        response = json.loads(res_str)
        
        # Check for errors
        if "error" in response:
            raise RuntimeError(f"MCP Server error: {response['error'].get('message')}")
            
        return response.get("result", {})
        
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Helper to invoke tools/call method on server."""
        result = self._send_request("tools/call", {
            "name": tool_name,
            "arguments": arguments
        })
        
        # Extract text content from MCP format response
        content = result.get("content", [])
        if content and len(content) > 0:
            return content[0].get("text", "")
        return "No content returned from tool."

    def write_file(self, path: str, content: str) -> str:
        """Write content to a file using Filesystem MCP server."""
        return self.call_tool("write_file", {"path": path, "content": content})
        
    def read_file(self, path: str) -> str:
        """Read content from a file using Filesystem MCP server."""
        return self.call_tool("read_file", {"path": path})
        
    def delete_file(self, path: str) -> str:
        """Delete a file using Filesystem MCP server."""
        return self.call_tool("delete_file", {"path": path})
        
    def list_directory(self, path: str) -> List[str]:
        """List directory files using Filesystem MCP server."""
        result_str = self.call_tool("list_directory", {"path": path})
        try:
            return json.loads(result_str)
        except json.JSONDecodeError:
            return [result_str]

# Context manager for clean resource lifecycle
class MCPConnection:
    def __init__(self, base_dir: Optional[str] = None):
        self.client = MCPClient(base_dir)
        
    def __enter__(self):
        self.client.start()
        return self.client
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.client.stop()
