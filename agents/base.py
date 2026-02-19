import os

import anthropic

MODEL = "claude-opus-4-5"
MAX_ITERATIONS = 30


class BaseAgent:
    system_prompt = "You are a helpful AI agent. Complete the given task thoroughly."
    tools: list[dict] = []
    tool_handlers: dict = {}

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    def run(self, task: str, context: str | None = None) -> str:
        system = self.system_prompt
        if context:
            system += f"\n\nAdditional context:\n{context}"

        messages = [{"role": "user", "content": task}]

        for _ in range(MAX_ITERATIONS):
            kwargs = {}
            if self.tools:
                kwargs["tools"] = self.tools

            response = self.client.messages.create(
                model=MODEL,
                max_tokens=8096,
                system=system,
                messages=messages,
                **kwargs,
            )

            messages.append({"role": "assistant", "content": response.content})

            if response.stop_reason == "end_turn":
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
                return ""

            if response.stop_reason == "tool_use":
                tool_results = []
                for block in response.content:
                    if block.type == "tool_use":
                        handler = self.tool_handlers.get(block.name)
                        if handler is None:
                            content = f"Unknown tool: {block.name}"
                            is_error = True
                        else:
                            try:
                                content = str(handler(**block.input))
                                is_error = False
                            except Exception as e:
                                content = f"Tool error: {e}"
                                is_error = True
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": content,
                            "is_error": is_error,
                        })
                messages.append({"role": "user", "content": tool_results})
            else:
                break

        return "Max iterations reached without a final response."
