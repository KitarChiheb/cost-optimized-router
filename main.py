"""
Main entry point for the cost-optimized-router terminal application.

This module provides a simple command-line interface for users to interact
with the cost-optimized model routing system.
"""

import sys
from typing import Optional
from router import create_router, CostOptimizedRouter


def print_welcome():
    """Print welcome message and instructions."""
    print("=" * 60)
    print("🤖 Cost-Optimized Router - AI Engineering Day 12")
    print("=" * 60)
    print("This app routes your prompts to the most cost-effective")
    print("free model based on token count. All costs shown are")
    print("simulated for learning purposes.")
    print()
    print("Commands:")
    print("  Type your prompt and press Enter")
    print("  'quit' or 'exit' to exit")
    print("  'help' to see this message")
    print("=" * 60)
    print()


def print_help():
    """Print help information."""
    print("\n📚 Cost-Optimized Router Help")
    print("-" * 30)
    print("This app automatically selects the best free model for you:")
    print("• < 200 tokens: Lightest model (fastest, cheapest)")
    print("• 200-800 tokens: Medium model (balanced)")
    print("• > 800 tokens: Most capable model (for complex tasks)")
    print()
    print("After each response, you'll see a detailed cost breakdown.")
    print("Remember: All models are free, costs are simulated for learning!")
    print()


def handle_user_input(router: CostOptimizedRouter, user_input: str) -> bool:
    """
    Process user input and route the request.
    
    Args:
        router (CostOptimizedRouter): The router instance
        user_input (str): User's input prompt
        
    Returns:
        bool: True if should continue, False if should exit
    """
    # Handle special commands
    if user_input.lower() in ['quit', 'exit']:
        print("\n👋 Goodbye! Thanks for using Cost-Optimized Router!")
        return False
    
    if user_input.lower() == 'help':
        print_help()
        return True
    
    if not user_input.strip():
        print("⚠️  Please enter a valid prompt.")
        return True
    
    # Process the request through the router
    print(f"\n🔄 Processing your request...")
    
    try:
        result = router.route_request(user_input)
        
        if result['success']:
            # Print the cost summary first (as required)
            print(result['cost_summary'])
            print()
            
            # Print the model response
            print(f"🤖 {result['selected_model_name']}:")
            print("-" * 40)
            print(result['response'])
            print()
        else:
            print(f"❌ Error: {result['error']}")
            print("Please check your API key and try again.")
            
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        print("Please check your setup and try again.")
    
    return True


def main():
    """Main application loop."""
    # Print welcome message
    print_welcome()
    
    # Create router instance (this will validate API key)
    try:
        router = create_router()
        print("✅ Router initialized successfully!")
        print()
    except ValueError as e:
        print(f"❌ Initialization failed: {str(e)}")
        print("\nTo fix this:")
        print("1. Create a .env file in this directory")
        print("2. Add: OPENROUTER_API_KEY=your_api_key_here")
        print("3. Get your free API key from https://openrouter.ai/keys")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error during initialization: {str(e)}")
        sys.exit(1)
    
    # Main interaction loop
    should_continue = True
    while should_continue:
        try:
            # Get user input
            user_input = input("💬 Your prompt: ").strip()
            
            # Process the input
            should_continue = handle_user_input(router, user_input)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using Cost-Optimized Router!")
            break
        except EOFError:
            print("\n\n👋 Goodbye! Thanks for using Cost-Optimized Router!")
            break


if __name__ == "__main__":
    main()
