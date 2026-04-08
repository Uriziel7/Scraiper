import httpx
import asyncio
import os
import sys
from dotenv import load_dotenv

load_dotenv()
JINA_API_KEY = os.getenv("JINA_API_KEY")


async def fetch_markdown(urls: list[str]) -> list[str | None]:
    async with httpx.AsyncClient(timeout=30.0) as client:
        tasks = [_fetch_single(client, url) for url in urls]
        return await asyncio.gather(*tasks)


async def _fetch_single(client: httpx.AsyncClient, url: str) -> str | None:
    jina_url = f"https://r.jina.ai/{url}"

    headers = {}
    if JINA_API_KEY:
        headers["Authorization"] = f"Bearer {JINA_API_KEY}"

    try:
        response = await client.get(jina_url, headers=headers)
        response.raise_for_status()
        return response.text
    except httpx.HTTPError as e:
        print(f"Error fetching markdown for {url}: {e}", file=sys.stderr)
        return None
