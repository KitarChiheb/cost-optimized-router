"""
Router module for the cost-optimized-router.

This module handles the core routing logic: counting tokens, selecting models,
making API calls to OpenRouter, and returning structured responses.
"""

import os
from typing import Dict, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv

from token_counter import count_tokens, analyze_tokens
from model_config import select_model, ModelInfo
from cost_analyzer import format_cost_summary, calculate_costs


# Load environment variables (including OPENROUTER_API_KEY)
load_dotenv()


class CostOptimizedRouter:
    """
    Main router class that handles model selection and API calls.
    """
    
    def __init__(self):
        """Initialize the router with OpenRouter client."""
        # Get API key from environment variables
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY not found in environment variables")
        
        # Initialize OpenAI client with OpenRouter base URL
        # OpenRouter is compatible with OpenAI API format
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )
    
    def route_request(self, prompt: str) -> Dict[str, Any]:
        """
        Route a request to the optimal model based on token count.
        
        Args:
            prompt (str): The user's input prompt
            
        Returns:
            Dict[str, Any]: Complete response including model choice, costs, and answer
        """
        # Step 1: Count tokens in the input prompt
        input_token_count = count_tokens(prompt)
        
        # Step 2: Select the appropriate model based on token count
        selected_model = select_model(input_token_count)
        
        # Step 3: Make the API call to OpenRouter
        try:
            response = self._call_model(prompt, selected_model)
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "prompt_tokens": input_token_count,
                "selected_model": selected_model.model_id
            }
        
        # Step 4: Count tokens in the model's response
        response_text = response.choices[0].message.content
        output_token_count = count_tokens(response_text)
        
        # Step 5: Calculate costs and format summary
        costs = calculate_costs(input_token_count, output_token_count, selected_model)
        cost_summary = format_cost_summary(input_token_count, output_token_count, selected_model)
        
        # Step 6: Return complete response dictionary
        return {
            "success": True,
            "prompt": prompt,
            "response": response_text,
            "prompt_tokens": input_token_count,
            "output_tokens": output_token_count,
            "selected_model": selected_model.model_id,
            "selected_model_name": selected_model.display_name,
            "costs": costs,
            "cost_summary": cost_summary
        }
    
    def _call_model(self, prompt: str, model: ModelInfo) -> Any:
        """
        Make an API call to the specified model.
        
        Args:
            prompt (str): The input prompt
            model (ModelInfo): Model to call
            
        Returns:
            Any: The API response from OpenAI/OpenRouter
        """
        # Use OpenAI SDK to make the call through OpenRouter
        # OpenRouter accepts OpenAI-compatible requests
        response = self.client.chat.completions.create(
            model=model.model_id,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,  # Balanced creativity and coherence
            max_tokens=1000   # Reasonable limit for most responses
        )
        
        return response


def create_router() -> CostOptimizedRouter:
    """
    Factory function to create a router instance.
    
    Returns:
        CostOptimizedRouter: Configured router instance
    """
    return CostOptimizedRouter()
