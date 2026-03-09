"""
Model configuration and routing logic for the cost-optimized-router.

This module defines the free models available on OpenRouter and their pricing,
along with the routing logic based on token count thresholds.
"""

from typing import Dict, List, Any
from dataclasses import dataclass


@dataclass
class ModelInfo:
    """
    Data class to store model information.
    
    Attributes:
        model_id: Exact OpenRouter model ID (must include :free suffix)
        display_name: Human-readable name for the model
        input_price_per_million: Simulated input price per 1M tokens
        output_price_per_million: Simulated output price per 1M tokens
    """
    model_id: str
    display_name: str
    input_price_per_million: float  # simulated for learning — actual usage is free
    output_price_per_million: float  # simulated for learning — actual usage is free


# Define the three free models in order from lightest to most capable
# These are exact model IDs from OpenRouter's free models collection
FREE_MODELS: List[ModelInfo] = [
    ModelInfo(
        model_id="nvidia/nemotron-nano-9b-v2:free",
        display_name="NVIDIA Nemotron Nano 9B V2",
        input_price_per_million=0.10,  # simulated for learning — actual usage is free
        output_price_per_million=0.30   # simulated for learning — actual usage is free
    ),
    ModelInfo(
        model_id="arcee-ai/trinity-mini:free", 
        display_name="Arcee AI Trinity Mini",
        input_price_per_million=0.20,  # simulated for learning — actual usage is free
        output_price_per_million=0.60   # simulated for learning — actual usage is free
    ),
    ModelInfo(
        model_id="stepfun/step-3.5-flash:free",
        display_name="StepFun Step 3.5 Flash", 
        input_price_per_million=0.50,  # simulated for learning — actual usage is free
        output_price_per_million=1.50   # simulated for learning — actual usage is free
    )
]

# Routing thresholds based on token count
ROUTING_THRESHOLDS: Dict[str, int] = {
    "light_max": 200,    # Use lightest model for under 200 tokens
    "medium_max": 800    # Use medium model for 200-800 tokens
}


def select_model(token_count: int) -> ModelInfo:
    """
    Select the appropriate model based on token count.
    
    Args:
        token_count (int): Number of tokens in the input prompt
        
    Returns:
        ModelInfo: The selected model information
    """
    if token_count < ROUTING_THRESHOLDS["light_max"]:
        # Under 200 tokens → lightest free model
        return FREE_MODELS[0]
    elif token_count <= ROUTING_THRESHOLDS["medium_max"]:
        # 200–800 tokens → medium free model  
        return FREE_MODELS[1]
    else:
        # Above 800 tokens → most capable free model
        return FREE_MODELS[2]


def get_all_models() -> List[ModelInfo]:
    """
    Get all available free models.
    
    Returns:
        List[ModelInfo]: List of all available model information
    """
    return FREE_MODELS.copy()


def get_routing_info() -> Dict[str, Any]:
    """
    Get routing configuration information.
    
    Returns:
        Dict[str, Any]: Dictionary containing routing thresholds and model info
    """
    return {
        "thresholds": ROUTING_THRESHOLDS,
        "models": [
            {
                "model_id": model.model_id,
                "display_name": model.display_name,
                "input_price_per_million": model.input_price_per_million,
                "output_price_per_million": model.output_price_per_million
            }
            for model in FREE_MODELS
        ]
    }
