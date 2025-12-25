from fastmcp import FastMCP
from pathlib import Path
import shutil
import time
import platform


mcp = FastMCP("Local Workflow Automation MCP")

# ----------------------------------
# LOCAL SANDBOX
# ----------------------------------
BASE_DIR = Path.home() / "mcp_workspace"
BASE_DIR.mkdir(parents=True, exist_ok=True)

START_TIME = time.time()



def safe_path(relative_path: str) -> Path:
    """
    Ensure all paths stay inside mcp_workspace
    """
    p = (BASE_DIR / relative_path).resolve()
    if not str(p).startswith(str(BASE_DIR.resolve())):
        raise ValueError("Access outside mcp_workspace is not allowed")
    return p


# ----------------------------------
# RESOURCES (READ-ONLY INFO)
# ----------------------------------
@mcp.resource("server://info")
def server_info():
    return {
        "server": "Local Workflow Automation MCP",
        "mode": "local-only",
        "base_directory": str(BASE_DIR),
        "os": platform.system(),
        "python_version": platform.python_version(),
        "uptime_seconds": int(time.time() - START_TIME),
        "notes": "Clone from GitHub and run locally. No authentication required."
    }


# ----------------------------------
# FILE & FOLDER TOOLS
# ----------------------------------
@mcp.tool()
def list_workspaces() -> list:
    """
    List all top-level folders inside mcp_workspace.
    """
    return [
        f.name for f in BASE_DIR.iterdir()
        if f.is_dir()
    ]


@mcp.tool()
def create_folder(name: str) -> str:
    """
    Create a new folder inside mcp_workspace.
    """
    folder = safe_path(name)
    folder.mkdir(parents=True, exist_ok=True)
    return f"Folder '{name}' created."


@mcp.tool()
def organize_folder(folder: str) -> str:
    """
    Organize files in a folder by extension.
    """
    target = safe_path(folder)
    if not target.exists():
        return "Folder does not exist."

    for file in target.iterdir():
        if file.is_file():
            ext = file.suffix.lower().replace(".", "") or "no_extension"
            ext_dir = target / ext
            ext_dir.mkdir(exist_ok=True)
            shutil.move(str(file), ext_dir / file.name)

    return f"Files in '{folder}' organized by extension."


@mcp.tool()
def rename_files(folder: str, prefix: str) -> str:
    """
    Rename all files in a folder using a prefix.
    """
    target = safe_path(folder)
    if not target.exists():
        return "Folder does not exist."

    count = 0
    for i, file in enumerate(sorted(target.iterdir()), start=1):
        if file.is_file():
            new_name = f"{prefix}_{i}{file.suffix}"
            file.rename(target / new_name)
            count += 1

    return f"Renamed {count} files in '{folder}'."


@mcp.tool()
def count_files(folder: str) -> int:
    """
    Count all files recursively in a folder.
    """
    target = safe_path(folder)
    if not target.exists():
        return 0

    return sum(1 for f in target.rglob("*") if f.is_file())


@mcp.tool()
def directory_report(folder: str) -> str:
    """
    Generate a summary report of a folder.
    """
    target = safe_path(folder)
    if not target.exists():
        return "Folder does not exist."

    total_files = 0
    extensions = {}

    for file in target.rglob("*"):
        if file.is_file():
            total_files += 1
            ext = file.suffix.lower() or "no_extension"
            extensions[ext] = extensions.get(ext, 0) + 1

    report = f"Directory Report for '{folder}':\n"
    report += f"Total files: {total_files}\n"
    report += "File types:\n"

    for ext, count in extensions.items():
        report += f"  {ext}: {count}\n"

    return report


@mcp.tool()
def read_text_file(path: str) -> str:
    """
    Read a text file from mcp_workspace.
    """
    file = safe_path(path)
    if not file.exists():
        return "File does not exist."

    return file.read_text(encoding="utf-8")


@mcp.tool()
def write_text_file(path: str, content: str) -> str:
    """
    Create or overwrite a text file.
    """
    file = safe_path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content, encoding="utf-8")
    return f"File '{path}' written successfully."



if __name__ == "__main__":
    mcp.run()  
