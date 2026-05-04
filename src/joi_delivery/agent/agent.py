"""
CustomerAgent — the orchestrator agent.

The scenario
------------
A customer messages JOI Delivery:

    "I want to add Wheat Bread to my cart. Will it arrive today?"

Your agent must handle this end-to-end:
    1. Guard the input (guardrails.py)
    2. Understand that there are TWO intents: add item + check delivery
    3. Search for the product by name         → tools.search_product()
    4. Add it to the cart                     → tools.add_to_cart()
    5. Check delivery time for the store      → tools.get_delivery_estimate()
    6. Synthesise a natural language response
    7. Guard the output before returning it   (guardrails.py)

"""

from langchain_ollama import OllamaLLM

from joi_delivery.agent.config import OLLAMA_BASE_URL, LLM_MODEL, SYSTEM_PROMPT
from joi_delivery.agent.guardrails import filter_input, detect_prompt_injection, detect_policy_violation, moderate_output
from joi_delivery.agent.tools import add_to_cart

llm = OllamaLLM(
    base_url=OLLAMA_BASE_URL,
    model=LLM_MODEL,
    temperature=0.3,
)


class CustomerAgent:
    def handle(self, user_id: str, message: str) -> str:
        """
        Handle a customer message end-to-end.

        Args:
            user_id: the customer's user ID, e.g. "user101"
            message: the customer's natural language message

        Returns:
            A natural language response string.
        """
        raise NotImplementedError
