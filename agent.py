#!/usr/bin/env python3
"""Robinhood MCP Trading Agent — conversational AI trading assistant."""

import os
import sys
from typing import Optional

import anthropic

ROBINHOOD_MCP_URL = "https://agent.robinhood.com/mcp/trading"
MODEL = "claude-opus-4-8"
SYSTEM_PROMPT = (
    "You are a helpful trading assistant with access to a Robinhood brokerage account "
    "via MCP tools. You can help users check their portfolio value, positions, and "
    "buying power; get account information; place equity orders (market, limit, stop); "
    "and review order history. Always confirm order details with the user before "
    "executing a trade. Be clear about risks and fees."
)


def create_client() -> anthropic.Anthropic:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Error: ANTHROPIC_API_KEY environment variable is not set.")
    return anthropic.Anthropic(api_key=api_key)


def build_mcp_config(auth_token: Optional[str]) -> tuple[list, list]:
    server: dict = {
        "type": "url",
        "url": ROBINHOOD_MCP_URL,
        "name": "robinhood-trading",
    }
    if auth_token:
        server["authorization_token"] = auth_token

    toolset = {
        "type": "mcp_toolset",
        "mcp_server_name": "robinhood-trading",
    }
    return [server], [toolset]


def send_message(
    client: anthropic.Anthropic,
    mcp_servers: list,
    tools: list,
    history: list,
    user_message: str,
) -> str:
    history.append({"role": "user", "content": user_message})

    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=history,
        mcp_servers=mcp_servers,
        tools=tools,
        betas=["mcp-client-2025-11-20"],
    )

    text_parts = [block.text for block in response.content if hasattr(block, "text")]
    assistant_reply = "".join(text_parts)
    history.append({"role": "assistant", "content": response.content})
    return assistant_reply


def main() -> None:
    auth_token = os.environ.get("ROBINHOOD_AUTH_TOKEN")
    client = create_client()
    mcp_servers, tools = build_mcp_config(auth_token)
    history: list = []

    print("Robinhood Trading Agent")
    print(f"MCP server : {ROBINHOOD_MCP_URL}")
    print("Type 'quit' to exit.")
    print("-" * 50)

    if not auth_token:
        print(
            "Warning: ROBINHOOD_AUTH_TOKEN is not set.\n"
            "Run the MCP inspector OAuth flow to obtain a token:\n"
            "  npx @modelcontextprotocol/inspector\n"
        )

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye.")
            break

        reply = send_message(client, mcp_servers, tools, history, user_input)
        if reply:
            print(f"Agent: {reply}\n")


if __name__ == "__main__":
    main()
