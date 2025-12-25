# Local Workflow Automation MCP Server

## Overview

This is an MCP (Model Context Protocol) server that provides local file and folder management capabilities. It allows users to organize files, manage directories, and perform common file operations within a secure sandboxed workspace (`mcp_workspace`). All operations are restricted to the workspace directory for security.

## Features

- **File Management**: Create, read, and write text files
- **Folder Operations**: Create folders, list workspaces, and organize files
- **File Organization**: Organize files by extension automatically
- **Batch Rename**: Rename multiple files with custom prefixes
- **Directory Analysis**: Count files and generate directory reports
- **Secure Sandbox**: All operations restricted to `mcp_workspace` directory
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Resource Endpoint**: Provides server information and status

## Installation

### Prerequisites

Ensure you have the following installed:

- Python 3.8+
- FastMCP

### Install FastMCP

```sh
pip install fastmcp
```

### Clone the Repository

```sh
git clone https://github.com/yourusername/local-workflow-automation-mcp.git
cd local-workflow-automation-mcp
```

## Integration with Claude

### Quick Install (Recommended)

The easiest way to install this MCP server in Claude Desktop is using the FastMCP command:

```sh
fastmcp install claude-desktop main.py
```

This command automatically configures the server in your Claude Desktop configuration.

### Manual Installation

Alternatively, you can manually add the following to your `claude_desktop_config.json` file:

```json
{
  "mcpServers": {
    "local-workflow": {
      "command": "/absolute/path/to/python",
      "args": [
        "/absolute/path/to/local-workflow-automation-mcp/main.py"
      ]
    }
  }
}
```

### Finding Your Python Path

To find your Python executable path, use the following command:

#### Windows (PowerShell):
```sh
(Get-Command python).Source
```

#### Windows (Command Prompt/Terminal):
```sh
where python
```

#### Linux/macOS (Terminal):
```sh
which python
```

This ensures that Claude can communicate with the Local Workflow Automation MCP server to manage files and folders dynamically.

## Available Tools

### File Operations
- `read_text_file(path)` - Read a text file from the workspace
- `write_text_file(path, content)` - Create or overwrite a text file

### Folder Operations
- `list_workspaces()` - List all top-level folders in mcp_workspace
- `create_folder(name)` - Create a new folder in the workspace
- `organize_folder(folder)` - Organize files by their extensions
- `rename_files(folder, prefix)` - Rename all files with a custom prefix

### Analysis Tools
- `count_files(folder)` - Count all files recursively in a folder
- `directory_report(folder)` - Generate a detailed summary report of a folder

## Workspace Structure

All operations are performed within the `mcp_workspace` directory, which is automatically created in your home directory:

```
~/mcp_workspace/
├── your_project_1/
├── your_project_2/
└── ...
```

## Security

- All file operations are sandboxed to the `mcp_workspace` directory
- Access outside the workspace is automatically blocked
- Safe path validation ensures no directory traversal attacks

## Contributing

1. Fork the repository.
2. Create a new branch:
   ```sh
   git checkout -b add-feature
   ```
3. Make changes and commit:
   ```sh
   git commit -m "Added a new feature"
   ```
4. Push to your fork:
   ```sh
   git push origin add-feature
   ```
5. Open a pull request.

## License

This MCP server is licensed under the MIT License. This means you are free to use, modify, and distribute the software, subject to the terms and conditions of the MIT License. For more details, please see the LICENSE file in the project repository.

## Author

Created with ❤️ for the MCP community. Contributions welcome! 🚀

## **Acknowledgments**  
- Thanks to the [FastMCP](https://github.com/jlowin/fastmcp) library for simplifying MCP server development.  
- Inspired by the open-source MCP ecosystem.
