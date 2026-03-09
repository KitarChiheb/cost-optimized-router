"""
Token counting module for the cost-optimized-router.

This module handles counting tokens using tiktoken with cl100k_base encoding,
which is the standard encoding used by most modern LLMs including GPT-4.
"""

import tiktoken
from typing import Dict, Any


def count_tokens(text: str) -> int:
    """
    Count the number of tokens in a given text using cl100k_base encoding.
    
    Args:
        text (str): The text to count tokens for
        
    Returns:
        int: The number of tokens in the text
    """
    # Get the encoding for cl100k_base (used by GPT-4, Claude 3, etc.)
    encoding = tiktoken.get_encoding("cl100k_base")
    
    # Encode the text and return the length (number of tokens)
    tokens = encoding.encode(text)
    return len(tokens)


def analyze_tokens(prompt: str) -> Dict[str, Any]:
    """
    Analyze tokens in a prompt for routing decisions.
    
    Args:
        prompt (str): The user prompt to analyze
        
    Returns:
        Dict[str, Any]: Dictionary containing token count and routing decision info
    """
    token_count = count_tokens(prompt)
    
    # Determine which model tier should be used based on token count
    if token_count < 200:
        tier = "light"
        reason = "Under 200 tokens - using lightest model for efficiency"
    elif token_count <= 800:
        tier = "medium"
        reason = "200-800 tokens - using medium model for balance"
    else:
        tier = "heavy"
        reason = "Over 800 tokens - using most capable model for complex tasks"
    
    return {
        "token_count": token_count,
        "recommended_tier": tier,
        "reason": reason
    }
