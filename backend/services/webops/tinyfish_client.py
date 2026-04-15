import os

import httpx


class TinyFishClient:
    """
    Thin wrapper around TinyFish endpoints.

    Endpoint paths are environment-driven because TinyFish deployments can expose
    different route layouts depending on account and gateway setup.
    """

    def __init__(self, api_key: str | None = None, base_url: str | None = None):
        self.api_key = api_key or os.getenv("TINYFISH_API_KEY")
        self.base_url = (base_url or os.getenv("TINYFISH_BASE_URL", "")).rstrip("/")
        self.search_path = os.getenv("TINYFISH_SEARCH_PATH", "/search")
        self.fetch_path = os.getenv("TINYFISH_FETCH_PATH", "/fetch")
        self.browser_path = os.getenv("TINYFISH_BROWSER_PATH", "/browser")
        if not self.api_key:
            raise RuntimeError("Missing TINYFISH_API_KEY environment variable.")
        if not self.base_url:
            raise RuntimeError("Missing TINYFISH_BASE_URL environment variable.")

    def _post(self, path: str, payload: dict):
        response = httpx.post(
            f"{self.base_url}{path}",
            json=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            timeout=90.0,
        )
        response.raise_for_status()
        return response.json()

    def search(self, query: str, max_results: int = 5):
        return self._post(self.search_path, {"query": query, "max_results": max_results})

    def fetch(self, url: str):
        return self._post(self.fetch_path, {"url": url})

    def run_browser_task(self, prompt: str, start_url: str | None = None):
        payload = {"prompt": prompt}
        if start_url:
            payload["start_url"] = start_url
        return self._post(self.browser_path, payload)

