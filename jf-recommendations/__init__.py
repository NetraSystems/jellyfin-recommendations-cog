"""Package for Jellyfin Recommendations cog."""

import json
from pathlib import Path

from redbot.core.bot import Red

from .jellyfin_recommendations import JellyfinRecommendations

# Automatically load the end user data statement from info.json
with Path(__file__).parent.joinpath("info.json").open() as fp:
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]


async def setup(bot: Red) -> None:
    """Load Jellyfin Recommendations cog."""
    # Initialize the class and add it to the bot
    cog = JellyfinRecommendations(bot)
    await bot.add_cog(cog)