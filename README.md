# Robinhood MCP Trading Agent

A conversational AI trading assistant powered by Claude and the
[Robinhood Agentic Trading](https://robinhood.com/us/en/agentic-trading/) MCP server.

## What it does

Connects Claude to your dedicated Robinhood agentic brokerage account so you can:

- Check portfolio value, positions, and buying power
- Get account information
- Place equity orders (market, limit, stop)
- Review order history

> **Beta:** Robinhood Agentic Trading currently supports equities only.
> Options, crypto, and futures are coming in a future release.

## Requirements

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)
- A Robinhood Agentic Trading account with an OAuth access token

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy and fill in credentials
cp .env.example .env
#    ANTHROPIC_API_KEY  — from console.anthropic.com
#    ROBINHOOD_AUTH_TOKEN — see "Obtaining a token" below
```

### Obtaining a Robinhood OAuth token

```bash
npx @modelcontextprotocol/inspector
```

1. Set transport to **SSE** or **Streamable HTTP**
2. Enter `https://agent.robinhood.com/mcp/trading`
3. Click **Open Auth Settings → Quick OAuth Flow** and authorize
4. Copy the `access_token` value into `.env` as `ROBINHOOD_AUTH_TOKEN`

## Running the agent

```bash
source .env   # or: export ANTHROPIC_API_KEY=... ROBINHOOD_AUTH_TOKEN=...
python agent.py
```

Example session:

```
You: What's my portfolio worth today?
Agent: Your portfolio is currently valued at $4,823.17 ...

You: Buy 5 shares of AAPL at market price
Agent: To confirm: buy 5 shares of AAPL at market price. Proceed? (yes/no)
```

## Claude Code integration

This repo includes `.claude/settings.json` which registers the Robinhood MCP
server with Claude Code. After authenticating (`claude mcp auth robinhood-trading`),
Claude Code sessions in this directory will have access to your trading account.

To add the server from the CLI:

```bash
claude mcp add robinhood-trading --transport http https://agent.robinhood.com/mcp/trading
```

## Security

- The agent operates on a **dedicated agentic account** isolated from your main
  Robinhood portfolio — only funds you explicitly deposit are accessible.
- `.env` is excluded from git via `.gitignore`. Never commit credentials.
- You can revoke agent access at any time from the Robinhood app.
