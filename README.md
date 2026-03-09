# Cost-Optimized Router

This project uses free OpenRouter models. Costs shown are simulated based on paid equivalents to demonstrate production cost optimization skills.

## What the Problem Is

Large Language Models (LLMs) are expensive to use in production. Without proper optimization, costs can quickly spiral out of control as token usage scales. Different models have different capabilities and pricing, making it crucial to route requests to the most cost-effective model for each specific task.

## What the Solution Is

The Cost-Optimized Router automatically analyzes input prompts and routes them to the most appropriate free model based on token count:

- **Light prompts (< 200 tokens)**: Route to the fastest, cheapest model
- **Medium prompts (200-800 tokens)**: Route to a balanced model  
- **Heavy prompts (> 800 tokens)**: Route to the most capable model

This teaches the same cost optimization skills used in production systems, just without spending money since we use free models.

## Architecture

```
User Input
    ↓
main.py (CLI Interface)
    ↓
router.py (Core Logic)
    ↓
┌─────────────────┬─────────────────┬─────────────────┐
│ token_counter   │ model_config    │ cost_analyzer   │
│ .py             │ .py             │ .py             │
│                 │                 │                 │
│ Count tokens    │ Select model    │ Calculate costs │
│ using tiktoken  │ based on count  │ and format      │
└─────────────────┴─────────────────┴─────────────────┘
    ↓
OpenRouter API (via OpenAI SDK)
    ↓
Model Response + Cost Summary
```

## Free Models Used

| Model | Token Threshold | Simulated Input Cost/M | Simulated Output Cost/M |
|-------|----------------|-----------------------|------------------------|
| NVIDIA Nemotron Nano 9B V2 | < 200 tokens | $0.10 | $0.30 |
| Arcee AI Trinity Mini | 200-800 tokens | $0.20 | $0.60 |
| StepFun Step 3.5 Flash | > 800 tokens | $0.50 | $1.50 |

*All costs are simulated for learning purposes. Actual model usage is free.*

## Installation and Setup

1. **Clone or create the project directory:**
   ```bash
   mkdir cost-optimized-router
   cd cost-optimized-router
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**
   - Get a free API key from [OpenRouter](https://openrouter.ai/keys)
   - Copy `.env.example` to `.env`
   - Edit `.env` and add your API key:
   ```
   OPENROUTER_API_KEY=your_actual_api_key_here
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

## Example Output

```
💬 Your prompt: What is artificial intelligence?

🔄 Processing your request...
----------------------------------------
[FREE - simulated cost for learning]
Prompt tokens:    7
Chosen model:     nvidia/nemotron-nano-9b-v2:free
Simulated input cost:   $0.00000070
Output tokens:          156
Simulated output cost:  $0.00004680
Simulated total cost:   $0.00004750
----------------------------------------

🤖 NVIDIA Nemotron Nano 9B V2:
----------------------------------------
Artificial intelligence (AI) refers to computer systems designed to perform tasks that typically require human intelligence...
```

## Features

- **Automatic Model Selection**: Routes to the optimal model based on token count
- **Real-time Cost Tracking**: Shows detailed cost breakdown for every request
- **Free Model Usage**: Uses only free OpenRouter models
- **Educational Pricing**: Simulated costs based on paid model equivalents
- **Clean CLI Interface**: Simple terminal-based interaction
- **Error Handling**: Graceful handling of API errors and invalid inputs

## Key Learning Concepts

This project demonstrates several important AI engineering concepts:

1. **Token Counting**: Using `tiktoken` to accurately count tokens
2. **Model Routing**: Selecting models based on input characteristics
3. **Cost Optimization**: Understanding and tracking LLM usage costs
4. **API Integration**: Using OpenAI SDK with OpenRouter
5. **Separation of Concerns**: Clean modular architecture
6. **Environment Configuration**: Secure API key management

## Commands

- Type any prompt to get a response
- `help` - Show help information
- `quit` or `exit` - Exit the application

## Technical Requirements

- Python 3.7+
- OpenRouter API key (free)
- Dependencies listed in `requirements.txt`
