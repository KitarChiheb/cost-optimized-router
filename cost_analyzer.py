"""
Cost analysis module for the cost-optimized-router.

This module calculates simulated costs based on token usage and model pricing.
All costs are simulated for learning purposes since we're using free models.
"""

from typing import Dict, Any
from model_config import ModelInfo


def calculate_costs(input_tokens: int, output_tokens: int, model: ModelInfo) -> Dict[str, float]:
    """
    Calculate simulated costs for a given model and token usage.
    
    Args:
        input_tokens (int): Number of input tokens (prompt)
        output_tokens (int): Number of output tokens (response)
        model (ModelInfo): Model information with pricing
        
    Returns:
        Dict[str, float]: Dictionary containing cost breakdown
    """
    # Convert price per million to price per token by dividing by 1,000,000
    # This is the standard unit conversion for token-based pricing
    input_cost_per_token = model.input_price_per_million / 1_000_000  # Convert from per-million to per-token
    output_cost_per_token = model.output_price_per_million / 1_000_000  # Convert from per-million to per-token
    
    # Calculate total costs by multiplying token count by per-token cost
    input_cost = input_tokens * input_cost_per_token
    output_cost = output_tokens * output_cost_per_token
    total_cost = input_cost + output_cost
    
    return {
        "input_cost": input_cost,
        "output_cost": output_cost, 
        "total_cost": total_cost
    }


def format_cost_summary(input_tokens: int, output_tokens: int, model: ModelInfo) -> str:
    """
    Format a clean, readable cost summary for display.
    
    Args:
        input_tokens (int): Number of input tokens
        output_tokens (int): Number of output tokens  
        model (ModelInfo): Model information
        
    Returns:
        str: Formatted cost summary string
    """
    costs = calculate_costs(input_tokens, output_tokens, model)
    
    # Format costs with 8 decimal places for precision (common in AI pricing)
    summary = f"""----------------------------------------
[FREE - simulated cost for learning]
Prompt tokens:    {input_tokens}
Chosen model:     {model.model_id}
Simulated input cost:   ${costs['input_cost']:.8f}
Output tokens:          {output_tokens}
Simulated output cost:  ${costs['output_cost']:.8f}
Simulated total cost:   ${costs['total_cost']:.8f}
----------------------------------------"""
    
    return summary


def analyze_cost_efficiency(input_tokens: int, output_tokens: int) -> Dict[str, Any]:
    """
    Analyze cost efficiency metrics for the request.
    
    Args:
        input_tokens (int): Number of input tokens
        output_tokens (int): Number of output tokens
        
    Returns:
        Dict[str, Any]: Dictionary containing efficiency metrics
    """
    total_tokens = input_tokens + output_tokens
    
    # Calculate output-to-input ratio (higher means more verbose responses)
    if input_tokens > 0:
        output_input_ratio = output_tokens / input_tokens
    else:
        output_input_ratio = 0
    
    # Determine efficiency category based on token usage patterns
    if total_tokens < 100:
        efficiency = "Very Efficient"
    elif total_tokens < 500:
        efficiency = "Efficient" 
    elif total_tokens < 1500:
        efficiency = "Moderate"
    else:
        efficiency = "High Usage"
    
    return {
        "total_tokens": total_tokens,
        "output_input_ratio": output_input_ratio,
        "efficiency_category": efficiency
    }
