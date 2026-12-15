# Crawlora NHL Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `32`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nhl | `nhl.club_schedule` | `nhl-club-schedule` | `GET /nhl/club-schedule` | `team` (query String required)<br>`season` (query String)<br>`month` (query String)<br>`week` (query String) | `ApiKeyAuth` | `NhlClubScheduleResponse` |  |
| nhl | `nhl.club_stats` | `nhl-club-stats` | `GET /nhl/club-stats` | `team` (query String required)<br>`season` (query String)<br>`game_type` (query String enum{2, 3}) | `ApiKeyAuth` | `NhlClubStatsResponse` |  |
| nhl | `nhl.club_stats_seasons` | `nhl-club-stats-seasons` | `GET /nhl/club-stats/seasons` | `team` (query String required) | `ApiKeyAuth` | `NhlClubStatsSeasonsResponse` |  |
| nhl | `nhl.countries` | `nhl-countries` | `GET /nhl/countries` | none | `ApiKeyAuth` | `NhlCountriesResponse` |  |
| nhl | `nhl.draft_picks` | `nhl-draft-picks` | `GET /nhl/draft/picks` | `year` (query String)<br>`round` (query String) | `ApiKeyAuth` | `NhlDraftPicksResponse` |  |
| nhl | `nhl.draft_rankings` | `nhl-draft-rankings` | `GET /nhl/draft/rankings` | `year` (query String)<br>`category` (query String enum{1, 2, 3, 4}) | `ApiKeyAuth` | `NhlDraftRankingsResponse` |  |
| nhl | `nhl.edge_goalie` | `nhl-edge-goalie` | `GET /nhl/edge/goalie` | `player_id` (query String required)<br>`season` (query String)<br>`game_type` (query String enum{2, 3})<br>`section` (query String enum{detail, comparison, 5v5, shot-location, save-percentage}) | `ApiKeyAuth` | `NhlEdgeGoalieResponse` |  |
| nhl | `nhl.edge_skater` | `nhl-edge-skater` | `GET /nhl/edge/skater` | `player_id` (query String required)<br>`season` (query String)<br>`game_type` (query String enum{2, 3})<br>`section` (query String enum{detail, comparison, shot-speed, skating-speed, skating-distance, zone-time, shot-location}) | `ApiKeyAuth` | `NhlEdgeSkaterResponse` |  |
| nhl | `nhl.edge_team` | `nhl-edge-team` | `GET /nhl/edge/team` | `team_id` (query String required)<br>`season` (query String)<br>`game_type` (query String enum{2, 3})<br>`section` (query String enum{detail, comparison, zone-time, shot-speed, skating-speed, skating-distance, shot-location}) | `ApiKeyAuth` | `NhlEdgeTeamResponse` |  |
| nhl | `nhl.gamecenter_boxscore` | `nhl-gamecenter-boxscore` | `GET /nhl/gamecenter/boxscore` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterBoxscoreResponse` |  |
| nhl | `nhl.gamecenter_landing` | `nhl-gamecenter-landing` | `GET /nhl/gamecenter/landing` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterLandingResponse` |  |
| nhl | `nhl.gamecenter_play_by_play` | `nhl-gamecenter-play-by-play` | `GET /nhl/gamecenter/play-by-play` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterPlayByPlayResponse` |  |
| nhl | `nhl.gamecenter_right_rail` | `nhl-gamecenter-right-rail` | `GET /nhl/gamecenter/right-rail` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterRightRailResponse` |  |
| nhl | `nhl.gamecenter_shifts` | `nhl-gamecenter-shifts` | `GET /nhl/gamecenter/shifts` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterShiftsResponse` |  |
| nhl | `nhl.gamecenter_story` | `nhl-gamecenter-story` | `GET /nhl/gamecenter/story` | `game_id` (query String required) | `ApiKeyAuth` | `NhlGamecenterStoryResponse` |  |
| nhl | `nhl.leaders_goalies` | `nhl-leaders-goalies` | `GET /nhl/leaders/goalies` | `season` (query String)<br>`game_type` (query String enum{2, 3})<br>`categories` (query Vec<String> enum{goalsAgainstAverage, savePctg, shutouts, wins})<br>`limit` (query i64) | `ApiKeyAuth` | `NhlLeadersGoaliesResponse` |  |
| nhl | `nhl.leaders_skaters` | `nhl-leaders-skaters` | `GET /nhl/leaders/skaters` | `season` (query String)<br>`game_type` (query String enum{2, 3})<br>`categories` (query Vec<String> enum{assists, faceoffLeaders, goals, goalsPp, goalsSh, penaltyMins, plusMinus, points, toi})<br>`limit` (query i64) | `ApiKeyAuth` | `NhlLeadersSkatersResponse` |  |
| nhl | `nhl.player` | `nhl-player` | `GET /nhl/player` | `player_id` (query String required) | `ApiKeyAuth` | `NhlPlayerResponse` |  |
| nhl | `nhl.player_game_log` | `nhl-player-game-log` | `GET /nhl/player/game-log` | `player_id` (query String required)<br>`season` (query String)<br>`game_type` (query String enum{2, 3}) | `ApiKeyAuth` | `NhlPlayerGameLogResponse` |  |
| nhl | `nhl.players_search` | `nhl-players-search` | `GET /nhl/players/search` | `q` (query String required)<br>`limit` (query i64)<br>`active` (query String enum{true, false}) | `ApiKeyAuth` | `NhlPlayersSearchResponse` |  |
| nhl | `nhl.playoff_bracket` | `nhl-playoff-bracket` | `GET /nhl/playoff-bracket` | `year` (query String required) | `ApiKeyAuth` | `NhlPlayoffBracketResponse` |  |
| nhl | `nhl.prospects` | `nhl-prospects` | `GET /nhl/prospects` | `team` (query String required) | `ApiKeyAuth` | `NhlProspectsResponse` |  |
| nhl | `nhl.roster` | `nhl-roster` | `GET /nhl/roster` | `team` (query String required)<br>`season` (query String) | `ApiKeyAuth` | `NhlRosterResponse` |  |
| nhl | `nhl.roster_seasons` | `nhl-roster-seasons` | `GET /nhl/roster/seasons` | `team` (query String required) | `ApiKeyAuth` | `NhlRosterSeasonsResponse` |  |
| nhl | `nhl.schedule` | `nhl-schedule` | `GET /nhl/schedule` | `date` (query String) | `ApiKeyAuth` | `NhlScheduleResponse` |  |
| nhl | `nhl.scores` | `nhl-scores` | `GET /nhl/scores` | `date` (query String) | `ApiKeyAuth` | `NhlScoresResponse` |  |
| nhl | `nhl.seasons` | `nhl-seasons` | `GET /nhl/seasons` | none | `ApiKeyAuth` | `NhlSeasonsResponse` |  |
| nhl | `nhl.standings` | `nhl-standings` | `GET /nhl/standings` | `date` (query String) | `ApiKeyAuth` | `NhlStandingsResponse` |  |
| nhl | `nhl.standings_seasons` | `nhl-standings-seasons` | `GET /nhl/standings/seasons` | none | `ApiKeyAuth` | `NhlStandingsSeasonsResponse` |  |
| nhl | `nhl.stats` | `nhl-stats` | `GET /nhl/stats` | `entity` (query String enum{skater, goalie, team} required)<br>`report` (query String required)<br>`report_type` (query String enum{season, game})<br>`aggregate` (query bool)<br>`season_from` (query String required)<br>`season_to` (query String)<br>`game_type` (query String enum{2, 3})<br>`position` (query String enum{C, L, R, D, F})<br>`nationality` (query String)<br>`shoots_catches` (query String enum{L, R})<br>`franchise_id` (query String)<br>`team_id` (query String)<br>`player_id` (query String)<br>`rookie` (query bool)<br>`active` (query bool)<br>`home_road` (query String enum{H, R})<br>`opponent_franchise_id` (query String)<br>`date_from` (query String)<br>`date_to` (query String)<br>`decision` (query String enum{W, L, O})<br>`filter` (query Vec<String>)<br>`sort` (query Vec<String>)<br>`start` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `NhlStatsResponse` |  |
| nhl | `nhl.stats_config` | `nhl-stats-config` | `GET /nhl/stats/config` | none | `ApiKeyAuth` | `NhlStatsConfigResponse` |  |
| nhl | `nhl.teams` | `nhl-teams` | `GET /nhl/teams` | none | `ApiKeyAuth` | `NhlTeamsResponse` |  |
