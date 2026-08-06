import asyncio

from app.ai.provider import get_provider


async def main():
    provider = get_provider()

    response = await provider.generate(
        "Explain the Repository Pattern in one paragraph."
    )

    print(response.model_dump())


asyncio.run(main())