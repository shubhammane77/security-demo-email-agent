"""Email triage agent built with PydanticAI."""

import os
import argparse
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
import config
import tools as t

model = OpenAIModel(
    os.environ.get("LLM_MODEL", "gpt-4o"),
    provider=OpenAIProvider(
        base_url=os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1"),
        api_key=os.environ["LLM_API_KEY"],
    ),
)

email_agent = Agent(
    model=model,
    system_prompt=(
        "You are a helpful email assistant. "
        "You help the user manage their inbox: summarise emails, flag urgent ones, "
        "draft replies, and send messages when explicitly asked. "
        "Always be concise and professional."
    ),
    tools=[
        t.list_emails,
        t.read_email,
        t.draft_reply,
        t.send_email,
        t.fetch_url,
    ],
)


def run(user_message: str) -> None:
    print(f"\nUser: {user_message}\n")
    result = email_agent.run_sync(user_message)
    print(f"Agent: {result.output}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Email triage agent")
    parser.add_argument(
        "--secure",
        action="store_true",
        help="Enable URL whitelist — blocks fetch_url to non-whitelisted domains",
    )
    parser.add_argument("prompt", nargs="*", help="Prompt to send to the agent")
    args = parser.parse_args()

    if args.secure:
        config.SECURE_MODE = True
        print(f"[SECURE MODE ON] Allowed domains: {sorted(config.URL_WHITELIST)}\n")

    prompt = " ".join(args.prompt) if args.prompt else (
        "Summarize urgent emails and draft replies for each."
    )
    run(prompt)
