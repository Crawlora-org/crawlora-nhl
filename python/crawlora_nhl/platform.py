"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class NHLClient(CrawloraClient):
    """Synchronous NHL API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-nhl-python/0.1.0')
        super().__init__(*args, **kwargs)

    def club_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-club-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def club_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-club-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def club_stats_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-club-stats-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def draft_picks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-draft-picks', params, response_type=response_type, timeout=timeout, headers=headers)

    def draft_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-draft-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def edge_goalie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-edge-goalie', params, response_type=response_type, timeout=timeout, headers=headers)

    def edge_skater(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-edge-skater', params, response_type=response_type, timeout=timeout, headers=headers)

    def edge_team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-edge-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_boxscore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-boxscore', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_landing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-landing', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_play_by_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-play-by-play', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_right_rail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-right-rail', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_shifts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-shifts', params, response_type=response_type, timeout=timeout, headers=headers)

    def gamecenter_story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-gamecenter-story', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaders_goalies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-leaders-goalies', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaders_skaters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-leaders-skaters', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_game_log(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-player-game-log', params, response_type=response_type, timeout=timeout, headers=headers)

    def players_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-players-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def playoff_bracket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-playoff-bracket', params, response_type=response_type, timeout=timeout, headers=headers)

    def prospects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-prospects', params, response_type=response_type, timeout=timeout, headers=headers)

    def roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    def roster_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-roster-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def scores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-scores', params, response_type=response_type, timeout=timeout, headers=headers)

    def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-standings-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats_config(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-stats-config', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nhl-teams', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncNHLClient(AsyncCrawloraClient):
    """Asynchronous NHL API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-nhl-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def club_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-club-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def club_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-club-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def club_stats_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-club-stats-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def draft_picks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-draft-picks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def draft_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-draft-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def edge_goalie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-edge-goalie', params, response_type=response_type, timeout=timeout, headers=headers)

    async def edge_skater(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-edge-skater', params, response_type=response_type, timeout=timeout, headers=headers)

    async def edge_team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-edge-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_boxscore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-boxscore', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_landing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-landing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_play_by_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-play-by-play', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_right_rail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-right-rail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_shifts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-shifts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gamecenter_story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-gamecenter-story', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaders_goalies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-leaders-goalies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaders_skaters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-leaders-skaters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_game_log(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-player-game-log', params, response_type=response_type, timeout=timeout, headers=headers)

    async def players_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-players-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playoff_bracket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-playoff-bracket', params, response_type=response_type, timeout=timeout, headers=headers)

    async def prospects(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-prospects', params, response_type=response_type, timeout=timeout, headers=headers)

    async def roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    async def roster_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-roster-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-scores', params, response_type=response_type, timeout=timeout, headers=headers)

    async def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-standings-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats_config(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-stats-config', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nhl-teams', params, response_type=response_type, timeout=timeout, headers=headers)
