from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelNhlObjectResponseDoc = TypedDict('ModelNhlObjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNhlObjectResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNhlObjectResponse = dict[str, Any]

ModelNhlStandingsResponseDoc = TypedDict('ModelNhlStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNhlStandingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNhlStandingsResponse = dict[str, Any]

ModelNhlScheduleResponseDoc = TypedDict('ModelNhlScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNhlScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNhlScheduleResponse = dict[str, Any]

ModelNhlRosterSeasonsResponseDoc = TypedDict('ModelNhlRosterSeasonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[int]],
    'msg': NotRequired[str],
}, total=False)

ModelNhlArrayResponseDoc = TypedDict('ModelNhlArrayResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[dict[str, Any]]],
    'msg': NotRequired[str],
}, total=False)

ModelNhlGamecenterResponseDoc = TypedDict('ModelNhlGamecenterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNhlGamecenterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNhlGamecenterResponse = dict[str, Any]

NhlClubScheduleResponse = ModelNhlObjectResponseDoc
NhlClubScheduleParams = TypedDict('NhlClubScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
    'season': NotRequired[str],
    'month': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

NhlClubStatsResponse = ModelNhlObjectResponseDoc
NhlClubStatsParams = TypedDict('NhlClubStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlClubStatsSeasonsResponse = ModelNhlArrayResponseDoc
NhlClubStatsSeasonsParams = TypedDict('NhlClubStatsSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
}, total=False)

NhlCountriesResponse = ModelNhlObjectResponseDoc
NhlCountriesParams = TypedDict('NhlCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NhlDraftPicksResponse = ModelNhlObjectResponseDoc
NhlDraftPicksParams = TypedDict('NhlDraftPicksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[str],
    'round': NotRequired[str],
}, total=False)

NhlDraftRankingsResponse = ModelNhlObjectResponseDoc
NhlDraftRankingsParams = TypedDict('NhlDraftRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[str],
    'category': NotRequired[Literal['1', '2', '3', '4']],
}, total=False)

NhlEdgeGoalieResponse = ModelNhlObjectResponseDoc
NhlEdgeGoalieParams = TypedDict('NhlEdgeGoalieParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', '5v5', 'shot-location', 'save-percentage']],
}, total=False)

NhlEdgeSkaterResponse = ModelNhlObjectResponseDoc
NhlEdgeSkaterParams = TypedDict('NhlEdgeSkaterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'shot-speed', 'skating-speed', 'skating-distance', 'zone-time', 'shot-location']],
}, total=False)

NhlEdgeTeamResponse = ModelNhlObjectResponseDoc
NhlEdgeTeamParams = TypedDict('NhlEdgeTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'zone-time', 'shot-speed', 'skating-speed', 'skating-distance', 'shot-location']],
}, total=False)

NhlGamecenterBoxscoreResponse = ModelNhlGamecenterResponseDoc
NhlGamecenterBoxscoreParams = TypedDict('NhlGamecenterBoxscoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterLandingResponse = ModelNhlObjectResponseDoc
NhlGamecenterLandingParams = TypedDict('NhlGamecenterLandingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterPlayByPlayResponse = ModelNhlGamecenterResponseDoc
NhlGamecenterPlayByPlayParams = TypedDict('NhlGamecenterPlayByPlayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterRightRailResponse = ModelNhlObjectResponseDoc
NhlGamecenterRightRailParams = TypedDict('NhlGamecenterRightRailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterShiftsResponse = ModelNhlObjectResponseDoc
NhlGamecenterShiftsParams = TypedDict('NhlGamecenterShiftsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterStoryResponse = ModelNhlObjectResponseDoc
NhlGamecenterStoryParams = TypedDict('NhlGamecenterStoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
}, total=False)

NhlLeadersGoaliesResponse = ModelNhlObjectResponseDoc
NhlLeadersGoaliesParams = TypedDict('NhlLeadersGoaliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['goalsAgainstAverage', 'savePctg', 'shutouts', 'wins']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersSkatersResponse = ModelNhlObjectResponseDoc
NhlLeadersSkatersParams = TypedDict('NhlLeadersSkatersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['assists', 'faceoffLeaders', 'goals', 'goalsPp', 'goalsSh', 'penaltyMins', 'plusMinus', 'points', 'toi']]],
    'limit': NotRequired[int],
}, total=False)

NhlPlayerResponse = ModelNhlObjectResponseDoc
NhlPlayerParams = TypedDict('NhlPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
}, total=False)

NhlPlayerGameLogResponse = ModelNhlObjectResponseDoc
NhlPlayerGameLogParams = TypedDict('NhlPlayerGameLogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlPlayersSearchResponse = ModelNhlArrayResponseDoc
NhlPlayersSearchParams = TypedDict('NhlPlayersSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
    'active': NotRequired[Literal['true', 'false']],
}, total=False)

NhlPlayoffBracketResponse = ModelNhlObjectResponseDoc
NhlPlayoffBracketParams = TypedDict('NhlPlayoffBracketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
}, total=False)

NhlProspectsResponse = ModelNhlObjectResponseDoc
NhlProspectsParams = TypedDict('NhlProspectsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
}, total=False)

NhlRosterResponse = ModelNhlObjectResponseDoc
NhlRosterParams = TypedDict('NhlRosterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
    'season': NotRequired[str],
}, total=False)

NhlRosterSeasonsResponse = ModelNhlRosterSeasonsResponseDoc
NhlRosterSeasonsParams = TypedDict('NhlRosterSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
}, total=False)

NhlScheduleResponse = ModelNhlScheduleResponseDoc
NhlScheduleParams = TypedDict('NhlScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
}, total=False)

NhlScoresResponse = ModelNhlObjectResponseDoc
NhlScoresParams = TypedDict('NhlScoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
}, total=False)

NhlSeasonsResponse = ModelAppResponse
NhlSeasonsParams = TypedDict('NhlSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NhlStandingsResponse = ModelNhlStandingsResponseDoc
NhlStandingsParams = TypedDict('NhlStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
}, total=False)

NhlStandingsSeasonsResponse = ModelNhlObjectResponseDoc
NhlStandingsSeasonsParams = TypedDict('NhlStandingsSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NhlStatsResponse = ModelNhlObjectResponseDoc
NhlStatsParams = TypedDict('NhlStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity': Required[Literal['skater', 'goalie', 'team']],
    'report': Required[str],
    'report_type': NotRequired[Literal['season', 'game']],
    'aggregate': NotRequired[bool],
    'season_from': Required[str],
    'season_to': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'position': NotRequired[Literal['C', 'L', 'R', 'D', 'F']],
    'nationality': NotRequired[str],
    'shoots_catches': NotRequired[Literal['L', 'R']],
    'franchise_id': NotRequired[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
    'rookie': NotRequired[bool],
    'active': NotRequired[bool],
    'home_road': NotRequired[Literal['H', 'R']],
    'opponent_franchise_id': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'decision': NotRequired[Literal['W', 'L', 'O']],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

NhlStatsConfigResponse = ModelNhlObjectResponseDoc
NhlStatsConfigParams = TypedDict('NhlStatsConfigParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NhlTeamsResponse = ModelNhlObjectResponseDoc
NhlTeamsParams = TypedDict('NhlTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class NhlGroup:
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleTextResponseParams]) -> str: ...
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleDefaultParams]) -> NhlClubScheduleResponse: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsStreamParams]) -> BinaryIO: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsTextResponseParams]) -> str: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsDefaultParams]) -> NhlClubStatsResponse: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsTextResponseParams]) -> str: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsDefaultParams]) -> NhlClubStatsSeasonsResponse: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesDefaultParams]) -> NhlCountriesResponse: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksTextResponseParams]) -> str: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksDefaultParams]) -> NhlDraftPicksResponse: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsTextResponseParams]) -> str: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsDefaultParams]) -> NhlDraftRankingsResponse: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieStreamParams]) -> BinaryIO: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieTextResponseParams]) -> str: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieDefaultParams]) -> NhlEdgeGoalieResponse: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterStreamParams]) -> BinaryIO: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterTextResponseParams]) -> str: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterDefaultParams]) -> NhlEdgeSkaterResponse: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamStreamParams]) -> BinaryIO: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamTextResponseParams]) -> str: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamDefaultParams]) -> NhlEdgeTeamResponse: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreTextResponseParams]) -> str: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreDefaultParams]) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingTextResponseParams]) -> str: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingDefaultParams]) -> NhlGamecenterLandingResponse: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayTextResponseParams]) -> str: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayDefaultParams]) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailTextResponseParams]) -> str: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailDefaultParams]) -> NhlGamecenterRightRailResponse: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsTextResponseParams]) -> str: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsDefaultParams]) -> NhlGamecenterShiftsResponse: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryTextResponseParams]) -> str: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryDefaultParams]) -> NhlGamecenterStoryResponse: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesStreamParams]) -> BinaryIO: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesTextResponseParams]) -> str: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesDefaultParams]) -> NhlLeadersGoaliesResponse: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersStreamParams]) -> BinaryIO: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersTextResponseParams]) -> str: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersDefaultParams]) -> NhlLeadersSkatersResponse: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerDefaultParams]) -> NhlPlayerResponse: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogStreamParams]) -> BinaryIO: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogTextResponseParams]) -> str: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogDefaultParams]) -> NhlPlayerGameLogResponse: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchTextResponseParams]) -> str: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchDefaultParams]) -> NhlPlayersSearchResponse: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketDefaultParams]) -> NhlPlayoffBracketResponse: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsStreamParams]) -> BinaryIO: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsTextResponseParams]) -> str: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsDefaultParams]) -> NhlProspectsResponse: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterStreamParams]) -> BinaryIO: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterTextResponseParams]) -> str: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterDefaultParams]) -> NhlRosterResponse: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsTextResponseParams]) -> str: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsDefaultParams]) -> NhlRosterSeasonsResponse: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleDefaultParams]) -> NhlScheduleResponse: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresDefaultParams]) -> NhlScoresResponse: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsDefaultParams]) -> NhlSeasonsResponse: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsDefaultParams]) -> NhlStandingsResponse: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsTextResponseParams]) -> str: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsDefaultParams]) -> NhlStandingsSeasonsResponse: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsDefaultParams]) -> NhlStatsResponse: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigStreamParams]) -> BinaryIO: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigTextResponseParams]) -> str: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigDefaultParams]) -> NhlStatsConfigResponse: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsDefaultParams]) -> NhlTeamsResponse: ...

OperationId = Literal[
    'nhl-club-schedule',
    'nhl-club-stats',
    'nhl-club-stats-seasons',
    'nhl-countries',
    'nhl-draft-picks',
    'nhl-draft-rankings',
    'nhl-edge-goalie',
    'nhl-edge-skater',
    'nhl-edge-team',
    'nhl-gamecenter-boxscore',
    'nhl-gamecenter-landing',
    'nhl-gamecenter-play-by-play',
    'nhl-gamecenter-right-rail',
    'nhl-gamecenter-shifts',
    'nhl-gamecenter-story',
    'nhl-leaders-goalies',
    'nhl-leaders-skaters',
    'nhl-player',
    'nhl-player-game-log',
    'nhl-players-search',
    'nhl-playoff-bracket',
    'nhl-prospects',
    'nhl-roster',
    'nhl-roster-seasons',
    'nhl-schedule',
    'nhl-scores',
    'nhl-seasons',
    'nhl-standings',
    'nhl-standings-seasons',
    'nhl-stats',
    'nhl-stats-config',
    'nhl-teams',
]

class CrawloraClient:
    nhl: NhlGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-club-schedule'],
        params: NhlClubScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-club-stats'],
        params: NhlClubStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-club-stats-seasons'],
        params: NhlClubStatsSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubStatsSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-countries'],
        params: NhlCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-draft-picks'],
        params: NhlDraftPicksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlDraftPicksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-draft-rankings'],
        params: NhlDraftRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlDraftRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-edge-goalie'],
        params: NhlEdgeGoalieParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeGoalieResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-edge-skater'],
        params: NhlEdgeSkaterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeSkaterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-edge-team'],
        params: NhlEdgeTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-boxscore'],
        params: NhlGamecenterBoxscoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-landing'],
        params: NhlGamecenterLandingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterLandingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-play-by-play'],
        params: NhlGamecenterPlayByPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-right-rail'],
        params: NhlGamecenterRightRailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterRightRailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-shifts'],
        params: NhlGamecenterShiftsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterShiftsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-gamecenter-story'],
        params: NhlGamecenterStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterStoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-leaders-goalies'],
        params: NhlLeadersGoaliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlLeadersGoaliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-leaders-skaters'],
        params: NhlLeadersSkatersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlLeadersSkatersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-player'],
        params: NhlPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-player-game-log'],
        params: NhlPlayerGameLogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayerGameLogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-players-search'],
        params: NhlPlayersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayersSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-playoff-bracket'],
        params: NhlPlayoffBracketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayoffBracketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-prospects'],
        params: NhlProspectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlProspectsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-roster'],
        params: NhlRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlRosterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-roster-seasons'],
        params: NhlRosterSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlRosterSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-schedule'],
        params: NhlScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-scores'],
        params: NhlScoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlScoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-seasons'],
        params: NhlSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-standings'],
        params: NhlStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-standings-seasons'],
        params: NhlStandingsSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStandingsSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-stats'],
        params: NhlStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-stats-config'],
        params: NhlStatsConfigParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStatsConfigResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nhl-teams'],
        params: NhlTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-club-schedule'],
        params: NhlClubScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-club-stats'],
        params: NhlClubStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-club-stats-seasons'],
        params: NhlClubStatsSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlClubStatsSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-countries'],
        params: NhlCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-draft-picks'],
        params: NhlDraftPicksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlDraftPicksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-draft-rankings'],
        params: NhlDraftRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlDraftRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-edge-goalie'],
        params: NhlEdgeGoalieParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeGoalieResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-edge-skater'],
        params: NhlEdgeSkaterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeSkaterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-edge-team'],
        params: NhlEdgeTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlEdgeTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-boxscore'],
        params: NhlGamecenterBoxscoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-landing'],
        params: NhlGamecenterLandingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterLandingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-play-by-play'],
        params: NhlGamecenterPlayByPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-right-rail'],
        params: NhlGamecenterRightRailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterRightRailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-shifts'],
        params: NhlGamecenterShiftsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterShiftsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-gamecenter-story'],
        params: NhlGamecenterStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlGamecenterStoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-leaders-goalies'],
        params: NhlLeadersGoaliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlLeadersGoaliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-leaders-skaters'],
        params: NhlLeadersSkatersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlLeadersSkatersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-player'],
        params: NhlPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-player-game-log'],
        params: NhlPlayerGameLogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayerGameLogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-players-search'],
        params: NhlPlayersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayersSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-playoff-bracket'],
        params: NhlPlayoffBracketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlPlayoffBracketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-prospects'],
        params: NhlProspectsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlProspectsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-roster'],
        params: NhlRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlRosterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-roster-seasons'],
        params: NhlRosterSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlRosterSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-schedule'],
        params: NhlScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-scores'],
        params: NhlScoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlScoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-seasons'],
        params: NhlSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-standings'],
        params: NhlStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-standings-seasons'],
        params: NhlStandingsSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStandingsSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-stats'],
        params: NhlStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-stats-config'],
        params: NhlStatsConfigParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlStatsConfigResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nhl-teams'],
        params: NhlTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NhlTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class NHLClient(CrawloraClient):
    def __enter__(self) -> NHLClient: ...
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleTextResponseParams]) -> str: ...
    @overload
    def club_schedule(self, **params: Unpack[NhlClubScheduleDefaultParams]) -> NhlClubScheduleResponse: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsStreamParams]) -> BinaryIO: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsTextResponseParams]) -> str: ...
    @overload
    def club_stats(self, **params: Unpack[NhlClubStatsDefaultParams]) -> NhlClubStatsResponse: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsTextResponseParams]) -> str: ...
    @overload
    def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsDefaultParams]) -> NhlClubStatsSeasonsResponse: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[NhlCountriesDefaultParams]) -> NhlCountriesResponse: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksTextResponseParams]) -> str: ...
    @overload
    def draft_picks(self, **params: Unpack[NhlDraftPicksDefaultParams]) -> NhlDraftPicksResponse: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsTextResponseParams]) -> str: ...
    @overload
    def draft_rankings(self, **params: Unpack[NhlDraftRankingsDefaultParams]) -> NhlDraftRankingsResponse: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieStreamParams]) -> BinaryIO: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieTextResponseParams]) -> str: ...
    @overload
    def edge_goalie(self, **params: Unpack[NhlEdgeGoalieDefaultParams]) -> NhlEdgeGoalieResponse: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterStreamParams]) -> BinaryIO: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterTextResponseParams]) -> str: ...
    @overload
    def edge_skater(self, **params: Unpack[NhlEdgeSkaterDefaultParams]) -> NhlEdgeSkaterResponse: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamStreamParams]) -> BinaryIO: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamTextResponseParams]) -> str: ...
    @overload
    def edge_team(self, **params: Unpack[NhlEdgeTeamDefaultParams]) -> NhlEdgeTeamResponse: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreTextResponseParams]) -> str: ...
    @overload
    def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreDefaultParams]) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingTextResponseParams]) -> str: ...
    @overload
    def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingDefaultParams]) -> NhlGamecenterLandingResponse: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayTextResponseParams]) -> str: ...
    @overload
    def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayDefaultParams]) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailTextResponseParams]) -> str: ...
    @overload
    def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailDefaultParams]) -> NhlGamecenterRightRailResponse: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsTextResponseParams]) -> str: ...
    @overload
    def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsDefaultParams]) -> NhlGamecenterShiftsResponse: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryStreamParams]) -> BinaryIO: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryTextResponseParams]) -> str: ...
    @overload
    def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryDefaultParams]) -> NhlGamecenterStoryResponse: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesStreamParams]) -> BinaryIO: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesTextResponseParams]) -> str: ...
    @overload
    def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesDefaultParams]) -> NhlLeadersGoaliesResponse: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersStreamParams]) -> BinaryIO: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersTextResponseParams]) -> str: ...
    @overload
    def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersDefaultParams]) -> NhlLeadersSkatersResponse: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[NhlPlayerDefaultParams]) -> NhlPlayerResponse: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogStreamParams]) -> BinaryIO: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogTextResponseParams]) -> str: ...
    @overload
    def player_game_log(self, **params: Unpack[NhlPlayerGameLogDefaultParams]) -> NhlPlayerGameLogResponse: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchTextResponseParams]) -> str: ...
    @overload
    def players_search(self, **params: Unpack[NhlPlayersSearchDefaultParams]) -> NhlPlayersSearchResponse: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketDefaultParams]) -> NhlPlayoffBracketResponse: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsStreamParams]) -> BinaryIO: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsTextResponseParams]) -> str: ...
    @overload
    def prospects(self, **params: Unpack[NhlProspectsDefaultParams]) -> NhlProspectsResponse: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterStreamParams]) -> BinaryIO: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterTextResponseParams]) -> str: ...
    @overload
    def roster(self, **params: Unpack[NhlRosterDefaultParams]) -> NhlRosterResponse: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsTextResponseParams]) -> str: ...
    @overload
    def roster_seasons(self, **params: Unpack[NhlRosterSeasonsDefaultParams]) -> NhlRosterSeasonsResponse: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[NhlScheduleDefaultParams]) -> NhlScheduleResponse: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[NhlScoresDefaultParams]) -> NhlScoresResponse: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[NhlSeasonsDefaultParams]) -> NhlSeasonsResponse: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[NhlStandingsDefaultParams]) -> NhlStandingsResponse: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsTextResponseParams]) -> str: ...
    @overload
    def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsDefaultParams]) -> NhlStandingsSeasonsResponse: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[NhlStatsDefaultParams]) -> NhlStatsResponse: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigStreamParams]) -> BinaryIO: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigTextResponseParams]) -> str: ...
    @overload
    def stats_config(self, **params: Unpack[NhlStatsConfigDefaultParams]) -> NhlStatsConfigResponse: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[NhlTeamsDefaultParams]) -> NhlTeamsResponse: ...

class AsyncNHLClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncNHLClient: ...
    nhl: _AsyncNhlGroup
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleTextResponseParams]) -> str: ...
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleDefaultParams]) -> NhlClubScheduleResponse: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsTextResponseParams]) -> str: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsDefaultParams]) -> NhlClubStatsResponse: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsTextResponseParams]) -> str: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsDefaultParams]) -> NhlClubStatsSeasonsResponse: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesDefaultParams]) -> NhlCountriesResponse: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksTextResponseParams]) -> str: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksDefaultParams]) -> NhlDraftPicksResponse: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsTextResponseParams]) -> str: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsDefaultParams]) -> NhlDraftRankingsResponse: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieTextResponseParams]) -> str: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieDefaultParams]) -> NhlEdgeGoalieResponse: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterTextResponseParams]) -> str: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterDefaultParams]) -> NhlEdgeSkaterResponse: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamTextResponseParams]) -> str: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamDefaultParams]) -> NhlEdgeTeamResponse: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreDefaultParams]) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingDefaultParams]) -> NhlGamecenterLandingResponse: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayDefaultParams]) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailDefaultParams]) -> NhlGamecenterRightRailResponse: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsDefaultParams]) -> NhlGamecenterShiftsResponse: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryDefaultParams]) -> NhlGamecenterStoryResponse: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesStreamParams]) -> BinaryIO: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesTextResponseParams]) -> str: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesDefaultParams]) -> NhlLeadersGoaliesResponse: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersStreamParams]) -> BinaryIO: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersTextResponseParams]) -> str: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersDefaultParams]) -> NhlLeadersSkatersResponse: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerDefaultParams]) -> NhlPlayerResponse: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogStreamParams]) -> BinaryIO: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogTextResponseParams]) -> str: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogDefaultParams]) -> NhlPlayerGameLogResponse: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchTextResponseParams]) -> str: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchDefaultParams]) -> NhlPlayersSearchResponse: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketDefaultParams]) -> NhlPlayoffBracketResponse: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsTextResponseParams]) -> str: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsDefaultParams]) -> NhlProspectsResponse: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterTextResponseParams]) -> str: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterDefaultParams]) -> NhlRosterResponse: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsTextResponseParams]) -> str: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsDefaultParams]) -> NhlRosterSeasonsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleDefaultParams]) -> NhlScheduleResponse: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresDefaultParams]) -> NhlScoresResponse: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsDefaultParams]) -> NhlSeasonsResponse: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsDefaultParams]) -> NhlStandingsResponse: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsTextResponseParams]) -> str: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsDefaultParams]) -> NhlStandingsSeasonsResponse: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsDefaultParams]) -> NhlStatsResponse: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigTextResponseParams]) -> str: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigDefaultParams]) -> NhlStatsConfigResponse: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsDefaultParams]) -> NhlTeamsResponse: ...

class _AsyncNhlGroup:
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleTextResponseParams]) -> str: ...
    @overload
    async def club_schedule(self, **params: Unpack[NhlClubScheduleDefaultParams]) -> NhlClubScheduleResponse: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsTextResponseParams]) -> str: ...
    @overload
    async def club_stats(self, **params: Unpack[NhlClubStatsDefaultParams]) -> NhlClubStatsResponse: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsTextResponseParams]) -> str: ...
    @overload
    async def club_stats_seasons(self, **params: Unpack[NhlClubStatsSeasonsDefaultParams]) -> NhlClubStatsSeasonsResponse: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[NhlCountriesDefaultParams]) -> NhlCountriesResponse: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksTextResponseParams]) -> str: ...
    @overload
    async def draft_picks(self, **params: Unpack[NhlDraftPicksDefaultParams]) -> NhlDraftPicksResponse: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsTextResponseParams]) -> str: ...
    @overload
    async def draft_rankings(self, **params: Unpack[NhlDraftRankingsDefaultParams]) -> NhlDraftRankingsResponse: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieTextResponseParams]) -> str: ...
    @overload
    async def edge_goalie(self, **params: Unpack[NhlEdgeGoalieDefaultParams]) -> NhlEdgeGoalieResponse: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterTextResponseParams]) -> str: ...
    @overload
    async def edge_skater(self, **params: Unpack[NhlEdgeSkaterDefaultParams]) -> NhlEdgeSkaterResponse: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamTextResponseParams]) -> str: ...
    @overload
    async def edge_team(self, **params: Unpack[NhlEdgeTeamDefaultParams]) -> NhlEdgeTeamResponse: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_boxscore(self, **params: Unpack[NhlGamecenterBoxscoreDefaultParams]) -> NhlGamecenterBoxscoreResponse: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_landing(self, **params: Unpack[NhlGamecenterLandingDefaultParams]) -> NhlGamecenterLandingResponse: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_play_by_play(self, **params: Unpack[NhlGamecenterPlayByPlayDefaultParams]) -> NhlGamecenterPlayByPlayResponse: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_right_rail(self, **params: Unpack[NhlGamecenterRightRailDefaultParams]) -> NhlGamecenterRightRailResponse: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_shifts(self, **params: Unpack[NhlGamecenterShiftsDefaultParams]) -> NhlGamecenterShiftsResponse: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryTextResponseParams]) -> str: ...
    @overload
    async def gamecenter_story(self, **params: Unpack[NhlGamecenterStoryDefaultParams]) -> NhlGamecenterStoryResponse: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesStreamParams]) -> BinaryIO: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesTextResponseParams]) -> str: ...
    @overload
    async def leaders_goalies(self, **params: Unpack[NhlLeadersGoaliesDefaultParams]) -> NhlLeadersGoaliesResponse: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersStreamParams]) -> BinaryIO: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersTextResponseParams]) -> str: ...
    @overload
    async def leaders_skaters(self, **params: Unpack[NhlLeadersSkatersDefaultParams]) -> NhlLeadersSkatersResponse: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[NhlPlayerDefaultParams]) -> NhlPlayerResponse: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogStreamParams]) -> BinaryIO: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogTextResponseParams]) -> str: ...
    @overload
    async def player_game_log(self, **params: Unpack[NhlPlayerGameLogDefaultParams]) -> NhlPlayerGameLogResponse: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchTextResponseParams]) -> str: ...
    @overload
    async def players_search(self, **params: Unpack[NhlPlayersSearchDefaultParams]) -> NhlPlayersSearchResponse: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[NhlPlayoffBracketDefaultParams]) -> NhlPlayoffBracketResponse: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsTextResponseParams]) -> str: ...
    @overload
    async def prospects(self, **params: Unpack[NhlProspectsDefaultParams]) -> NhlProspectsResponse: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterTextResponseParams]) -> str: ...
    @overload
    async def roster(self, **params: Unpack[NhlRosterDefaultParams]) -> NhlRosterResponse: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsTextResponseParams]) -> str: ...
    @overload
    async def roster_seasons(self, **params: Unpack[NhlRosterSeasonsDefaultParams]) -> NhlRosterSeasonsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[NhlScheduleDefaultParams]) -> NhlScheduleResponse: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[NhlScoresDefaultParams]) -> NhlScoresResponse: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[NhlSeasonsDefaultParams]) -> NhlSeasonsResponse: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[NhlStandingsDefaultParams]) -> NhlStandingsResponse: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsTextResponseParams]) -> str: ...
    @overload
    async def standings_seasons(self, **params: Unpack[NhlStandingsSeasonsDefaultParams]) -> NhlStandingsSeasonsResponse: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[NhlStatsDefaultParams]) -> NhlStatsResponse: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigTextResponseParams]) -> str: ...
    @overload
    async def stats_config(self, **params: Unpack[NhlStatsConfigDefaultParams]) -> NhlStatsConfigResponse: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[NhlTeamsDefaultParams]) -> NhlTeamsResponse: ...

NhlClubScheduleDefaultParams = TypedDict('NhlClubScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
    'season': NotRequired[str],
    'month': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

NhlClubScheduleTextResponseParams = TypedDict('NhlClubScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
    'season': NotRequired[str],
    'month': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

NhlClubScheduleStreamParams = TypedDict('NhlClubScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
    'season': NotRequired[str],
    'month': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

NhlClubStatsDefaultParams = TypedDict('NhlClubStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlClubStatsTextResponseParams = TypedDict('NhlClubStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlClubStatsStreamParams = TypedDict('NhlClubStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlClubStatsSeasonsDefaultParams = TypedDict('NhlClubStatsSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
}, total=False)

NhlClubStatsSeasonsTextResponseParams = TypedDict('NhlClubStatsSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
}, total=False)

NhlClubStatsSeasonsStreamParams = TypedDict('NhlClubStatsSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
}, total=False)

NhlCountriesDefaultParams = TypedDict('NhlCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NhlCountriesTextResponseParams = TypedDict('NhlCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NhlCountriesStreamParams = TypedDict('NhlCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NhlDraftPicksDefaultParams = TypedDict('NhlDraftPicksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[str],
    'round': NotRequired[str],
}, total=False)

NhlDraftPicksTextResponseParams = TypedDict('NhlDraftPicksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[str],
    'round': NotRequired[str],
}, total=False)

NhlDraftPicksStreamParams = TypedDict('NhlDraftPicksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[str],
    'round': NotRequired[str],
}, total=False)

NhlDraftRankingsDefaultParams = TypedDict('NhlDraftRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[str],
    'category': NotRequired[Literal['1', '2', '3', '4']],
}, total=False)

NhlDraftRankingsTextResponseParams = TypedDict('NhlDraftRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[str],
    'category': NotRequired[Literal['1', '2', '3', '4']],
}, total=False)

NhlDraftRankingsStreamParams = TypedDict('NhlDraftRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[str],
    'category': NotRequired[Literal['1', '2', '3', '4']],
}, total=False)

NhlEdgeGoalieDefaultParams = TypedDict('NhlEdgeGoalieDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', '5v5', 'shot-location', 'save-percentage']],
}, total=False)

NhlEdgeGoalieTextResponseParams = TypedDict('NhlEdgeGoalieTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', '5v5', 'shot-location', 'save-percentage']],
}, total=False)

NhlEdgeGoalieStreamParams = TypedDict('NhlEdgeGoalieStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', '5v5', 'shot-location', 'save-percentage']],
}, total=False)

NhlEdgeSkaterDefaultParams = TypedDict('NhlEdgeSkaterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'shot-speed', 'skating-speed', 'skating-distance', 'zone-time', 'shot-location']],
}, total=False)

NhlEdgeSkaterTextResponseParams = TypedDict('NhlEdgeSkaterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'shot-speed', 'skating-speed', 'skating-distance', 'zone-time', 'shot-location']],
}, total=False)

NhlEdgeSkaterStreamParams = TypedDict('NhlEdgeSkaterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'shot-speed', 'skating-speed', 'skating-distance', 'zone-time', 'shot-location']],
}, total=False)

NhlEdgeTeamDefaultParams = TypedDict('NhlEdgeTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'zone-time', 'shot-speed', 'skating-speed', 'skating-distance', 'shot-location']],
}, total=False)

NhlEdgeTeamTextResponseParams = TypedDict('NhlEdgeTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'zone-time', 'shot-speed', 'skating-speed', 'skating-distance', 'shot-location']],
}, total=False)

NhlEdgeTeamStreamParams = TypedDict('NhlEdgeTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'section': NotRequired[Literal['detail', 'comparison', 'zone-time', 'shot-speed', 'skating-speed', 'skating-distance', 'shot-location']],
}, total=False)

NhlGamecenterBoxscoreDefaultParams = TypedDict('NhlGamecenterBoxscoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterBoxscoreTextResponseParams = TypedDict('NhlGamecenterBoxscoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterBoxscoreStreamParams = TypedDict('NhlGamecenterBoxscoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterLandingDefaultParams = TypedDict('NhlGamecenterLandingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterLandingTextResponseParams = TypedDict('NhlGamecenterLandingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterLandingStreamParams = TypedDict('NhlGamecenterLandingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterPlayByPlayDefaultParams = TypedDict('NhlGamecenterPlayByPlayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterPlayByPlayTextResponseParams = TypedDict('NhlGamecenterPlayByPlayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterPlayByPlayStreamParams = TypedDict('NhlGamecenterPlayByPlayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterRightRailDefaultParams = TypedDict('NhlGamecenterRightRailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterRightRailTextResponseParams = TypedDict('NhlGamecenterRightRailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterRightRailStreamParams = TypedDict('NhlGamecenterRightRailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterShiftsDefaultParams = TypedDict('NhlGamecenterShiftsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterShiftsTextResponseParams = TypedDict('NhlGamecenterShiftsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterShiftsStreamParams = TypedDict('NhlGamecenterShiftsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterStoryDefaultParams = TypedDict('NhlGamecenterStoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterStoryTextResponseParams = TypedDict('NhlGamecenterStoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
}, total=False)

NhlGamecenterStoryStreamParams = TypedDict('NhlGamecenterStoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
}, total=False)

NhlLeadersGoaliesDefaultParams = TypedDict('NhlLeadersGoaliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['goalsAgainstAverage', 'savePctg', 'shutouts', 'wins']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersGoaliesTextResponseParams = TypedDict('NhlLeadersGoaliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['goalsAgainstAverage', 'savePctg', 'shutouts', 'wins']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersGoaliesStreamParams = TypedDict('NhlLeadersGoaliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['goalsAgainstAverage', 'savePctg', 'shutouts', 'wins']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersSkatersDefaultParams = TypedDict('NhlLeadersSkatersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['assists', 'faceoffLeaders', 'goals', 'goalsPp', 'goalsSh', 'penaltyMins', 'plusMinus', 'points', 'toi']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersSkatersTextResponseParams = TypedDict('NhlLeadersSkatersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['assists', 'faceoffLeaders', 'goals', 'goalsPp', 'goalsSh', 'penaltyMins', 'plusMinus', 'points', 'toi']]],
    'limit': NotRequired[int],
}, total=False)

NhlLeadersSkatersStreamParams = TypedDict('NhlLeadersSkatersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'categories': NotRequired[list[Literal['assists', 'faceoffLeaders', 'goals', 'goalsPp', 'goalsSh', 'penaltyMins', 'plusMinus', 'points', 'toi']]],
    'limit': NotRequired[int],
}, total=False)

NhlPlayerDefaultParams = TypedDict('NhlPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
}, total=False)

NhlPlayerTextResponseParams = TypedDict('NhlPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
}, total=False)

NhlPlayerStreamParams = TypedDict('NhlPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
}, total=False)

NhlPlayerGameLogDefaultParams = TypedDict('NhlPlayerGameLogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlPlayerGameLogTextResponseParams = TypedDict('NhlPlayerGameLogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlPlayerGameLogStreamParams = TypedDict('NhlPlayerGameLogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'season': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
}, total=False)

NhlPlayersSearchDefaultParams = TypedDict('NhlPlayersSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'active': NotRequired[Literal['true', 'false']],
}, total=False)

NhlPlayersSearchTextResponseParams = TypedDict('NhlPlayersSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'active': NotRequired[Literal['true', 'false']],
}, total=False)

NhlPlayersSearchStreamParams = TypedDict('NhlPlayersSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'active': NotRequired[Literal['true', 'false']],
}, total=False)

NhlPlayoffBracketDefaultParams = TypedDict('NhlPlayoffBracketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
}, total=False)

NhlPlayoffBracketTextResponseParams = TypedDict('NhlPlayoffBracketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
}, total=False)

NhlPlayoffBracketStreamParams = TypedDict('NhlPlayoffBracketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
}, total=False)

NhlProspectsDefaultParams = TypedDict('NhlProspectsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
}, total=False)

NhlProspectsTextResponseParams = TypedDict('NhlProspectsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
}, total=False)

NhlProspectsStreamParams = TypedDict('NhlProspectsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
}, total=False)

NhlRosterDefaultParams = TypedDict('NhlRosterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
    'season': NotRequired[str],
}, total=False)

NhlRosterTextResponseParams = TypedDict('NhlRosterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
    'season': NotRequired[str],
}, total=False)

NhlRosterStreamParams = TypedDict('NhlRosterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
    'season': NotRequired[str],
}, total=False)

NhlRosterSeasonsDefaultParams = TypedDict('NhlRosterSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
}, total=False)

NhlRosterSeasonsTextResponseParams = TypedDict('NhlRosterSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
}, total=False)

NhlRosterSeasonsStreamParams = TypedDict('NhlRosterSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
}, total=False)

NhlScheduleDefaultParams = TypedDict('NhlScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
}, total=False)

NhlScheduleTextResponseParams = TypedDict('NhlScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
}, total=False)

NhlScheduleStreamParams = TypedDict('NhlScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
}, total=False)

NhlScoresDefaultParams = TypedDict('NhlScoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
}, total=False)

NhlScoresTextResponseParams = TypedDict('NhlScoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
}, total=False)

NhlScoresStreamParams = TypedDict('NhlScoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
}, total=False)

NhlSeasonsDefaultParams = TypedDict('NhlSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NhlSeasonsTextResponseParams = TypedDict('NhlSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NhlSeasonsStreamParams = TypedDict('NhlSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NhlStandingsDefaultParams = TypedDict('NhlStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
}, total=False)

NhlStandingsTextResponseParams = TypedDict('NhlStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
}, total=False)

NhlStandingsStreamParams = TypedDict('NhlStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
}, total=False)

NhlStandingsSeasonsDefaultParams = TypedDict('NhlStandingsSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NhlStandingsSeasonsTextResponseParams = TypedDict('NhlStandingsSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NhlStandingsSeasonsStreamParams = TypedDict('NhlStandingsSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NhlStatsDefaultParams = TypedDict('NhlStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity': Required[Literal['skater', 'goalie', 'team']],
    'report': Required[str],
    'report_type': NotRequired[Literal['season', 'game']],
    'aggregate': NotRequired[bool],
    'season_from': Required[str],
    'season_to': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'position': NotRequired[Literal['C', 'L', 'R', 'D', 'F']],
    'nationality': NotRequired[str],
    'shoots_catches': NotRequired[Literal['L', 'R']],
    'franchise_id': NotRequired[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
    'rookie': NotRequired[bool],
    'active': NotRequired[bool],
    'home_road': NotRequired[Literal['H', 'R']],
    'opponent_franchise_id': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'decision': NotRequired[Literal['W', 'L', 'O']],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

NhlStatsTextResponseParams = TypedDict('NhlStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity': Required[Literal['skater', 'goalie', 'team']],
    'report': Required[str],
    'report_type': NotRequired[Literal['season', 'game']],
    'aggregate': NotRequired[bool],
    'season_from': Required[str],
    'season_to': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'position': NotRequired[Literal['C', 'L', 'R', 'D', 'F']],
    'nationality': NotRequired[str],
    'shoots_catches': NotRequired[Literal['L', 'R']],
    'franchise_id': NotRequired[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
    'rookie': NotRequired[bool],
    'active': NotRequired[bool],
    'home_road': NotRequired[Literal['H', 'R']],
    'opponent_franchise_id': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'decision': NotRequired[Literal['W', 'L', 'O']],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

NhlStatsStreamParams = TypedDict('NhlStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity': Required[Literal['skater', 'goalie', 'team']],
    'report': Required[str],
    'report_type': NotRequired[Literal['season', 'game']],
    'aggregate': NotRequired[bool],
    'season_from': Required[str],
    'season_to': NotRequired[str],
    'game_type': NotRequired[Literal['2', '3']],
    'position': NotRequired[Literal['C', 'L', 'R', 'D', 'F']],
    'nationality': NotRequired[str],
    'shoots_catches': NotRequired[Literal['L', 'R']],
    'franchise_id': NotRequired[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
    'rookie': NotRequired[bool],
    'active': NotRequired[bool],
    'home_road': NotRequired[Literal['H', 'R']],
    'opponent_franchise_id': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'decision': NotRequired[Literal['W', 'L', 'O']],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

NhlStatsConfigDefaultParams = TypedDict('NhlStatsConfigDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NhlStatsConfigTextResponseParams = TypedDict('NhlStatsConfigTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NhlStatsConfigStreamParams = TypedDict('NhlStatsConfigStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NhlTeamsDefaultParams = TypedDict('NhlTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NhlTeamsTextResponseParams = TypedDict('NhlTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NhlTeamsStreamParams = TypedDict('NhlTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
