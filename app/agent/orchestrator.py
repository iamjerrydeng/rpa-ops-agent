"""Agent orchestrator — manages the conversation loop with OpenAI."""

import logging
from typing import Any

from openai import OpenAI
from sqlalchemy.orm import Session

from app.agent.prompts import SYSTEM_PROMPT
from app.agent.tools import TOOL_DEFINITIONS, execute_tool
from app.config import get_settings

logger = logging.getLogger("rpa_ops_agent")

# Maximum tool-call iterations to prevent infinite loops
MAX_TOOL_ROUNDS = 10


class AgentOrchestrator:
    """Stateless orchestrator: takes a message + history, returns a response."""

    def __init__(self) -> None:
        settings = get_settings()
        self._client = OpenAI(api_key=settings.openai_api_key)
        self._model = settings.openai_model

    def run(
        self,
        user_message: str,
        conversation_history: list[dict[str, Any]],
        session: Session,
    ) -> str:
        """
        Process a user message through the agent loop.

        1. Append user message to history.
        2. Call OpenAI with tools.
        3. If the model requests tool calls, execute them and loop.
        4. Return the final text response.
        """
        conversation_history.append({"role": "user", "content": user_message})
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history

        for round_num in range(1, MAX_TOOL_ROUNDS + 1):
            logger.info("Agent round %d — calling OpenAI", round_num)

            response = self._client.responses.create(
                model=self._model,
                input=messages,
                tools=TOOL_DEFINITIONS,
            )

            # Separate tool calls from text output
            tool_calls = [item for item in response.output if item.type == "function_call"]

            if not tool_calls:
                # No tool calls — extract final text and return
                final_text = self._extract_text(response.output)
                conversation_history.append({"role": "assistant", "content": final_text})
                logger.info("Agent completed in %d round(s)", round_num)
                return final_text

            # Process tool calls
            logger.info("Agent requesting %d tool call(s)", len(tool_calls))
            messages.append({"role": "assistant", "content": response.output})

            for call in tool_calls:
                logger.info("Executing tool: %s(%s)", call.name, call.arguments[:200])
                result = execute_tool(call.name, call.arguments, session)
                messages.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": result,
                })

        # Safety: if we hit max rounds, return what we have
        logger.warning("Agent hit max tool rounds (%d)", MAX_TOOL_ROUNDS)
        conversation_history.append({
            "role": "assistant",
            "content": "I completed multiple lookups but hit the processing limit. Here is what I found so far.",
        })
        return "I completed multiple lookups but hit the processing limit. Please try a more specific question."

    @staticmethod
    def _extract_text(output: list[Any]) -> str:
        """Extract text content from the response output items."""
        parts: list[str] = []
        for item in output:
            if hasattr(item, "text"):
                parts.append(item.text)
        return "\n".join(parts) if parts else "I processed your request but have no additional commentary."
