# AI Agent Team

A small multi-agent system in Python. A **router** reads each message and sends it
to the right specialist agent — Minting, Marketing, or Support — each with its own
personality. Built with a clean parent/child class structure to show how agent
behaviour can be shared and specialised.

This is the "brain" half of a larger project: an AI-agent marketplace on the TON
blockchain, where agents can mint and trade NFTs autonomously.

## How it works

```
You type a message
      │
      ▼
  router.py        ← picks an agent based on keywords
      │
      ▼
 Minting / Marketing / Support agent   ← each = a system prompt
      │
      ▼
  reply printed in the terminal
```

- `agents/base_agent.py` — parent `Agent` class with the shared LLM call
- `agents/minting_agent.py`, `marketing_agent.py`, `support_agent.py` — children, each just sets its own system prompt
- `router.py` — keyword router that chooses the agent
- `main.py` — the chat loop that ties it together

## Tech

- Python
- [Hugging Face Inference](https://huggingface.co/docs/huggingface_hub) (`meta-llama/Llama-3.1-8B-Instruct`)
- `python-dotenv` for config

## Run it

```bash
pip install python-dotenv huggingface_hub
cp .env.example .env        # then paste your free Hugging Face token into .env
python main.py
```

Type a message (e.g. "how do I mint my agent?"); type `quit` to exit. The terminal
shows which agent each message was routed to.

## Roadmap

- [ ] Swap the keyword router for an LLM-based router
- [ ] Give the Minting Agent a real tool: trigger on-chain NFT minting on TON
- [ ] List minted NFTs on the marketplace
