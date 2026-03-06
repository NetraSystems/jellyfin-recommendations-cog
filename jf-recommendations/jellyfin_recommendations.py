import aiohttp
import discord
import json
from typing import Optional

from redbot.core import commands, Config, checks
from redbot.core.utils.chat_formatting import success, error, info
from .jellyfin_api import JellyfinAPI


class JellyfinRecommendations(commands.Cog):
    """
    AI-based recommendation tool for Jellyfin.
    """

    def __init__(self, bot):
        self.bot = bot
        # Unique identifier for this cog's config
        self.config = Config.get_conf(self, identifier=8273645192, force_registration=True)
        
        # Default settings
        default_global = {
            "jellyfin_url": None,
            "jellyfin_api_key": None,
            "openai_api_key": None,
        }
        self.config.register_global(**default_global)
        self.session = aiohttp.ClientSession()

    def cog_unload(self):
        """ Cleanup when the cog is unloaded. """
        # Close the aiohttp session to prevent memory leaks
        self.bot.loop.create_task(self.session.close())

    @commands.group()
    @checks.is_owner()
    async def recommendationset(self, ctx: commands.Context):
        """
        Manage Jellyfin Recommendation settings.
        """
        if ctx.invoked_subcommand is None:
            url = await self.config.jellyfin_url()
            jf_key = "Set" if await self.config.jellyfin_api_key() else "Not Set"
            ai_key = "Set" if await self.config.openai_api_key() else "Not Set"
            
            msg = (
                f"**Jellyfin Recommendations Configuration:**\n"
                f"URL: {url if url else 'Not configured'}\n"
                f"Jellyfin API Key: {jf_key}\n"
                f"OpenAI API Key: {ai_key}"
            )
            await ctx.send(info(msg))

    @recommendationset.command()
    async def url(self, ctx: commands.Context, url: str):
        """Set the Jellyfin server URL."""
        url = url.strip("/")
        await self.config.jellyfin_url.set(url)
        await ctx.send(success(f"Jellyfin URL set to: {url}"))

    @recommendationset.command()
    async def jfkey(self, ctx: commands.Context, key: str):
        """Set the Jellyfin API Key."""
        await self.config.jellyfin_api_key.set(key)
        await ctx.send(success("Jellyfin API Key saved."))
        await ctx.message.delete()

    @recommendationset.command()
    async def aikey(self, ctx: commands.Context, key: str):
        """Set the OpenAI API Key."""
        await self.config.openai_api_key.set(key)
        await ctx.send(success("AI API Key saved."))
        await ctx.message.delete()

    @commands.command()
    async def recommend(self, ctx: commands.Context, *, query: str=None):
        """Ask for a recommendation!"""
        url = await self.config.jellyfin_url()
        api_key = await self.config.jellyfin_api_key()

        if not url or not api_key:
            return await ctx.send("Jellyfin is not configured. Use `[p]recommendationset` first.")

        # Initialize the API helper
        jf_api = JellyfinAPI(url, api_key, self.session)
        
        await ctx.send("Checking your library...")
        
        # Fetch data
        data = await jf_api.get_latest_movies(limit=5)
        
        if data and "Items" in data:
            items = data["Items"]
            # Just listing names for now
            titles = "\n".join([item["Name"] for item in items])
            await ctx.author.send(f"Here are some recent titles from your server:\n{titles}")
        else:
            await ctx.send("Could not fetch data from Jellyfin.")
