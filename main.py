from client.llm_client import LLMClient
from typing import Any
import asyncio
import click

from client.response import StreamEventType


async def run(messages: list[dict[str, Any]]):  # ← Fix #2: list not dict
    client = LLMClient()
    # async for event in client.chat_completion(messages, True):
    #     print(event)
    full_response = []
    async for event in client.chat_completion(messages, stream=True):
        if event.type == StreamEventType.TEXT_DELTA:
            if event.text_delta:
                full_response.append(event.text_delta.content)
                print(event.text_delta.content, end="", flush=True)  # Stream to console
        elif event.type == StreamEventType.MESSAGE_COMPLETE:
            print(f"\n\nUsage: {event.usage}")
    
    return "".join(full_response)


@click.command()
@click.argument("prompt", required=False)
def main(prompt: str | None):
  
    user_message = prompt if prompt is not None else "Hey, whats up"
    print(f"User prompt: {user_message}")
    
    messages = [{
        'role': 'user',
        'content': user_message  
    }]
    asyncio.run(run(messages))
    print("done")



if __name__ == "__main__":
    main()