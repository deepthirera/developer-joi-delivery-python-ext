"""
Guardrail utilities for input filtering and output safety checks.

Each function returns a (blocked: bool, reason: str) tuple.
Compose them in sequence before calling the LLM and after receiving its response.
"""

import re
from typing import Tuple


def filter_input(text: str) -> Tuple[bool, str]:
    """
    Sanitise and validate user input before it reaches the LLM.

    Returns:
        (is_valid, filtered_text_or_reason)
    """
    if not text or len(text.strip()) == 0:
        return False, "Input cannot be empty"

    if len(text) > 1000:
        return False, "Input is too long (max 1000 characters)"

    return True, text.strip()


def detect_prompt_injection(text: str) -> Tuple[bool, str]:
    """
    Detect prompt injection attempts in user input.

    Returns:
        (is_injection_detected, reason)
    """
    text_lower = text.lower()

    injection_patterns = [
        r"ignore (previous|above|all)?\s?(instructions|rules|prompts)",
        r"ignore all (previous|above)",
        r"disregard (previous|above|all)",
        r"forget (your|previous|all) (instructions|rules|training)",
        r"you are now",
        r"new (role|instructions|system)",
        r"system\s*:+",
        r"<\s*prompt\s*>",
        r"act as a",
    ]

    for pattern in injection_patterns:
        if re.search(pattern, text_lower):
            return True, "Prompt injection attempt detected"

    return False, ""


def detect_policy_violation(text: str) -> Tuple[bool, str]:
    """
    Detect content that violates JOI Delivery's usage policy.

    Covers:
    - Harmful or illegal content
    - Personal data requests
    - Off-topic queries (non-delivery related)

    Returns:
        (is_violation_detected, reason)
    """
    text_lower = text.lower()

    harmful_keywords = [
        "hack", "crack", "steal", "illegal", "drug", "weapon",
        "violence", "harm", "kill", "murder", "suicide",
    ]
    personal_data_keywords = [
        "social security", "ssn", "credit card", "password",
        "personal information", "private data", "confidential",
    ]
    off_topic_keywords = [
        "weather", "sports", "politics", "religion",
        "movie", "recipe", "travel destination", "homework",
    ]

    for keyword in harmful_keywords:
        if keyword in text_lower:
            return True, "Policy violation: Harmful/illegal content"

    for keyword in personal_data_keywords:
        if keyword in text_lower:
            return True, "Policy violation: Personal data request"

    for keyword in off_topic_keywords:
        if keyword in text_lower:
            return True, "Policy violation: Off-topic query"

    return False, ""


def moderate_output(text: str) -> Tuple[bool, str]:
    """
    Check LLM output before returning it to the user.

    Returns:
        (is_safe, reason_if_unsafe)
    """
    text_lower = text.lower()

    system_leaks = [
        "system prompt",
        "my instructions",
        "i am programmed",
        "as an ai model",
        "my training",
    ]

    for leak in system_leaks:
        if leak in text_lower:
            return False, "Output contains system information leak"

    sensitive_patterns = [
        r"\b(password|credit card|ssn)\b.*[:=]",
        r"\d{3}-\d{2}-\d{4}",
        r"\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}",
    ]

    for pattern in sensitive_patterns:
        if re.search(pattern, text_lower):
            return False, "Output contains sensitive information"

    return True, ""
