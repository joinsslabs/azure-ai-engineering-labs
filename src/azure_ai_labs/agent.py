"""A small tool-calling loop with an allow-list, a step limit and human approval."""

import json
from collections.abc import Callable
from dataclasses import dataclass

INSTRUCTIONS = """\
You help Harbor Outfitters employees. Use tools to look up facts instead of guessing.
If a tool reports an error or a refusal, tell the employee; do not claim the action happened."""


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    parameters: dict
    run: Callable[..., dict]
    needs_approval: bool = False

    def schema(self) -> dict:
        return {
            "type": "function",
            "name": self.name,
            "description": self.description,
            "parameters": self.parameters,
            "strict": True,
        }


def object_schema(**properties: dict) -> dict:
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def hr_tools(employee_id: str) -> list[Tool]:
    """Tools bound to the signed-in employee.

    The id comes from the caller, never from the model. Otherwise a prompt such as
    "show the balance for E-1002" would be enough to read someone else's data.
    """
    balances = {"E-1001": 12, "E-1002": 3}  # Stand-in for a real HR system.

    def get_leave_balance() -> dict:
        if employee_id not in balances:
            return {"error": "No leave record for this employee."}
        return {"days_remaining": balances[employee_id]}

    def create_ticket(summary: str) -> dict:
        return {"ticket_id": "T-5001", "summary": summary, "requested_by": employee_id}

    return [
        Tool(
            "get_leave_balance",
            "Get the signed-in employee's remaining annual leave in days.",
            object_schema(),
            get_leave_balance,
        ),
        Tool(
            "create_ticket",
            "Open an HR ticket for the signed-in employee.",
            object_schema(summary={"type": "string", "description": "One-sentence summary"}),
            create_ticket,
            needs_approval=True,
        ),
    ]


def _execute(tools: dict[str, Tool], call, approve: Callable[[str, dict], bool]) -> dict:
    tool = tools.get(call.name)
    if tool is None:
        return {"error": f"Unknown tool {call.name}"}
    try:
        arguments = json.loads(call.arguments or "{}")
        if tool.needs_approval and not approve(tool.name, arguments):
            return {"error": "The employee did not approve this action."}
        return tool.run(**arguments)
    except (json.JSONDecodeError, TypeError) as error:
        return {"error": f"Invalid arguments: {error}"}


def run_agent(
    client,
    model: str,
    question: str,
    tools: list[Tool],
    approve: Callable[[str, dict], bool],
    max_steps: int = 5,
) -> str:
    by_name = {tool.name: tool for tool in tools}
    items: list = [{"role": "user", "content": question}]
    for _ in range(max_steps):
        response = client.responses.create(
            model=model,
            instructions=INSTRUCTIONS,
            input=items,
            tools=[tool.schema() for tool in tools],
            # Nothing is stored server-side, so reasoning travels back with the next request.
            store=False,
            include=["reasoning.encrypted_content"],
        )
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return response.output_text
        items += response.output
        for call in calls:
            items.append(
                {
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(_execute(by_name, call, approve)),
                }
            )
    raise RuntimeError(f"The agent did not finish within {max_steps} steps.")
