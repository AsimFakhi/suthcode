from client.llm_client import LLMClient
from typing import Any
import asyncio
import click


async def run(messages: dict[str, Any]):
    client = LLMClient()
    async for event in  client.chat_completion(messages, True):
        print(event)

@click.command()
@click.argument("prompt", required=False)
def main(
    prompt:str | None
):
    print(prompt)
    messages= [{
        'role':'user',
        'content':'Hey, whats up'
    }]
    asyncio.run(run(messages))
    print("done")


# if __name__ == "__main__":
#     asyncio.run(main())


main()