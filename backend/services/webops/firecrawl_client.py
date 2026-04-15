import os

import httpx


class FirecrawlClient:
    def __init__(self, api_key: str | None = None, base_url: str | None = None):
        self.api_key = api_key or os.getenv("FIRECRAWL_API_KEY")
        self.base_url = (
            base_url or os.getenv("FIRECRAWL_BASE_URL", "https://api.firecrawl.dev/v1")
        ).rstrip("/")
        if not self.api_key:
            raise RuntimeError("Missing FIRECRAWL_API_KEY environment variable.")

    def _post(self, path: str, payload: dict):
        response = httpx.post(
            f"{self.base_url}/{path.lstrip('/')}",
            json=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            timeout=60.0,
        )
        response.raise_for_status()
        return response.json()

    def scrape(self, url: str, formats: list[str] | None = None):
        return self._post(
            "/scrape",
            {
                "url": url,
                "formats": formats or ["markdown"],
            },
        )

    def crawl(self, url: str, limit: int = 25):
        return self._post(
            "/crawl",
            {
                "url": url,
                "limit": limit,
                "scrapeOptions": {"formats": ["markdown"]},
            },
        )

