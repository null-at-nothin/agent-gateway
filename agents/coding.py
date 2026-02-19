from agents.base import BaseAgent
from tools.bash import SCHEMA as BASH_SCHEMA
from tools.bash import bash
from tools.file_tools import LIST_SCHEMA, READ_SCHEMA, WRITE_SCHEMA
from tools.file_tools import list_directory, read_file, write_file


class CodingAgent(BaseAgent):
    system_prompt = (
        "You are a coding-focused AI agent with access to bash execution and file system tools. "
        "Complete coding tasks by reading, writing, and executing code. "
        "Use bash to run tests, install dependencies, and verify your work."
    )
    tools = [BASH_SCHEMA, READ_SCHEMA, WRITE_SCHEMA, LIST_SCHEMA]
    tool_handlers = {
        "bash": bash,
        "read_file": read_file,
        "write_file": write_file,
        "list_directory": list_directory,
    }
