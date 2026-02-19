from pathlib import Path

READ_SCHEMA = {
    "name": "read_file",
    "description": "Read the text contents of a file.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path to the file to read"},
        },
        "required": ["path"],
    },
}

WRITE_SCHEMA = {
    "name": "write_file",
    "description": "Write text content to a file, creating it if it doesn't exist.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Path to the file to write"},
            "content": {"type": "string", "description": "Content to write"},
        },
        "required": ["path", "content"],
    },
}

LIST_SCHEMA = {
    "name": "list_directory",
    "description": "List files and directories at a given path.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Directory path to list (default: current directory)",
            },
        },
        "required": [],
    },
}


def read_file(path: str) -> str:
    return Path(path).read_text()


def write_file(path: str, content: str) -> str:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)
    return f"Wrote {len(content)} bytes to {path}"


def list_directory(path: str = ".") -> str:
    p = Path(path)
    if not p.is_dir():
        return f"Not a directory: {path}"
    items = [
        f"{'d' if x.is_dir() else 'f'}  {x.name}"
        for x in sorted(p.iterdir())
    ]
    return "\n".join(items) if items else "(empty)"
