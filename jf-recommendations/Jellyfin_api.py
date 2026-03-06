import aiohttp
import logging

log = logging.getLogger("red.jellyfin_recommendations.api")

class JellyfinAPI:
    """Handles communication with the Jellyfin API."""

    def __init__(self, url: str, api_key: str, session: aiohttp.ClientSession):
        self.url = url.rstrip("/")
        self.api_key = api_key
        self.session = session
        self.headers = {
            "X-Emby-Token": self.api_key,
            "Content-Type": "application/json"
        }

    async def get_latest_movies(self, limit: int = 10):
        """
        Fetches the latest movies from the Jellyfin server.
        """
        # API Endpoint for latest items
        endpoint = f"{self.url}/Items?IncludeItemTypes=Movie&Limit={limit}&Recursive=True&SortBy=DateCreated&SortOrder=Descending"
        
        try:
            async with self.session.get(endpoint, headers=self.headers) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    log.error(f"Jellyfin API error: {response.status}")
                    return None
        except Exception as e:
            log.error(f"Failed to connect to Jellyfin: {e}")
            return None

    async def get_item_info(self, item_id: str):
        """
        Get detailed information about a specific movie or show.
        """
        endpoint = f"{self.url}/Items/{item_id}/PlaybackInfo"
        # This is just a placeholder, Jellyfin has many endpoints for metadata
        return await self.get_latest_movies() # Dummy return for structure