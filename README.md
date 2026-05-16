# Multi-Agent Finance Assistant (LangChain + LangGraph)

## What it does

This project is a **multi-agent AI system** that routes user queries to specialized agents:

- Stock Agent  
- Crypto Agent  
- FX Agent  

A router agent decides which specialist should handle the request.

---

## Architecture

- LangChain LLM (GPT-4o-mini)  
- LangGraph for orchestration  
- Tool-based agents per domain  
- Conditional routing system  

---

## Environment Variables

- OPENAI_API_KEY=your_openai_key
- ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key
- EXCHANGE_API_KEY=your_exchange_rate_api_key

---

## Example Usage

### Crypto Agent
- **You**: What is Bitcoin price? 
- **Assistant**: Bitcoin price is $43,200

### Stock Agent
- **You**: TSLA stock price
- **Assistant**: TSLA stock price is $245.88

### FX Agent
- **You**: Convert 100 USD to EUR
- **Assistant**: 100 USD = 92.1 EUR

---

## Run

```bash
uv pip install -r requirements.txt
uv run python main.py
