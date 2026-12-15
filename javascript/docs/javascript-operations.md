# Crawlora NHL JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `32`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nhl | `nhl.clubSchedule` | `nhl-club-schedule` | `GET /nhl/club-schedule` | `team` (query string required)<br>`season` (query string)<br>`month` (query string)<br>`week` (query string) | `ApiKeyAuth` | `NhlClubScheduleResponse` |  |
| nhl | `nhl.clubStats` | `nhl-club-stats` | `GET /nhl/club-stats` | `team` (query string required)<br>`season` (query string)<br>`game_type` (query "2" \| "3") | `ApiKeyAuth` | `NhlClubStatsResponse` |  |
| nhl | `nhl.clubStatsSeasons` | `nhl-club-stats-seasons` | `GET /nhl/club-stats/seasons` | `team` (query string required) | `ApiKeyAuth` | `NhlClubStatsSeasonsResponse` |  |
| nhl | `nhl.countries` | `nhl-countries` | `GET /nhl/countries` | none | `ApiKeyAuth` | `NhlCountriesResponse` |  |
| nhl | `nhl.draftPicks` | `nhl-draft-picks` | `GET /nhl/draft/picks` | `year` (query string)<br>`round` (query string) | `ApiKeyAuth` | `NhlDraftPicksResponse` |  |
| nhl | `nhl.draftRankings` | `nhl-draft-rankings` | `GET /nhl/draft/rankings` | `year` (query string)<br>`category` (query "1" \| "2" \| "3" \| "4") | `ApiKeyAuth` | `NhlDraftRankingsResponse` |  |
| nhl | `nhl.edgeGoalie` | `nhl-edge-goalie` | `GET /nhl/edge/goalie` | `player_id` (query string required)<br>`season` (query string)<br>`game_type` (query "2" \| "3")<br>`section` (query "detail" \| "comparison" \| "5v5" \| "shot-location" \| "save-percentage") | `ApiKeyAuth` | `NhlEdgeGoalieResponse` |  |
| nhl | `nhl.edgeSkater` | `nhl-edge-skater` | `GET /nhl/edge/skater` | `player_id` (query string required)<br>`season` (query string)<br>`game_type` (query "2" \| "3")<br>`section` (query "detail" \| "comparison" \| "shot-speed" \| "skating-speed" \| "skating-distance" \| "zone-time" \| "shot-location") | `ApiKeyAuth` | `NhlEdgeSkaterResponse` |  |
| nhl | `nhl.edgeTeam` | `nhl-edge-team` | `GET /nhl/edge/team` | `team_id` (query string required)<br>`season` (query string)<br>`game_type` (query "2" \| "3")<br>`section` (query "detail" \| "comparison" \| "zone-time" \| "shot-speed" \| "skating-speed" \| "skating-distance" \| "shot-location") | `ApiKeyAuth` | `NhlEdgeTeamResponse` |  |
| nhl | `nhl.gamecenterBoxscore` | `nhl-gamecenter-boxscore` | `GET /nhl/gamecenter/boxscore` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterBoxscoreResponse` |  |
| nhl | `nhl.gamecenterLanding` | `nhl-gamecenter-landing` | `GET /nhl/gamecenter/landing` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterLandingResponse` |  |
| nhl | `nhl.gamecenterPlayByPlay` | `nhl-gamecenter-play-by-play` | `GET /nhl/gamecenter/play-by-play` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterPlayByPlayResponse` |  |
| nhl | `nhl.gamecenterRightRail` | `nhl-gamecenter-right-rail` | `GET /nhl/gamecenter/right-rail` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterRightRailResponse` |  |
| nhl | `nhl.gamecenterShifts` | `nhl-gamecenter-shifts` | `GET /nhl/gamecenter/shifts` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterShiftsResponse` |  |
| nhl | `nhl.gamecenterStory` | `nhl-gamecenter-story` | `GET /nhl/gamecenter/story` | `game_id` (query string required) | `ApiKeyAuth` | `NhlGamecenterStoryResponse` |  |
| nhl | `nhl.leadersGoalies` | `nhl-leaders-goalies` | `GET /nhl/leaders/goalies` | `season` (query string)<br>`game_type` (query "2" \| "3")<br>`categories` (query Array<"goalsAgainstAverage" \| "savePctg" \| "shutouts" \| "wins">)<br>`limit` (query number) | `ApiKeyAuth` | `NhlLeadersGoaliesResponse` |  |
| nhl | `nhl.leadersSkaters` | `nhl-leaders-skaters` | `GET /nhl/leaders/skaters` | `season` (query string)<br>`game_type` (query "2" \| "3")<br>`categories` (query Array<"assists" \| "faceoffLeaders" \| "goals" \| "goalsPp" \| "goalsSh" \| "penaltyMins" \| "plusMinus" \| "points" \| "toi">)<br>`limit` (query number) | `ApiKeyAuth` | `NhlLeadersSkatersResponse` |  |
| nhl | `nhl.player` | `nhl-player` | `GET /nhl/player` | `player_id` (query string required) | `ApiKeyAuth` | `NhlPlayerResponse` |  |
| nhl | `nhl.playerGameLog` | `nhl-player-game-log` | `GET /nhl/player/game-log` | `player_id` (query string required)<br>`season` (query string)<br>`game_type` (query "2" \| "3") | `ApiKeyAuth` | `NhlPlayerGameLogResponse` |  |
| nhl | `nhl.playersSearch` | `nhl-players-search` | `GET /nhl/players/search` | `q` (query string required)<br>`limit` (query number)<br>`active` (query "true" \| "false") | `ApiKeyAuth` | `NhlPlayersSearchResponse` |  |
| nhl | `nhl.playoffBracket` | `nhl-playoff-bracket` | `GET /nhl/playoff-bracket` | `year` (query string required) | `ApiKeyAuth` | `NhlPlayoffBracketResponse` |  |
| nhl | `nhl.prospects` | `nhl-prospects` | `GET /nhl/prospects` | `team` (query string required) | `ApiKeyAuth` | `NhlProspectsResponse` |  |
| nhl | `nhl.roster` | `nhl-roster` | `GET /nhl/roster` | `team` (query string required)<br>`season` (query string) | `ApiKeyAuth` | `NhlRosterResponse` |  |
| nhl | `nhl.rosterSeasons` | `nhl-roster-seasons` | `GET /nhl/roster/seasons` | `team` (query string required) | `ApiKeyAuth` | `NhlRosterSeasonsResponse` |  |
| nhl | `nhl.schedule` | `nhl-schedule` | `GET /nhl/schedule` | `date` (query string) | `ApiKeyAuth` | `NhlScheduleResponse` |  |
| nhl | `nhl.scores` | `nhl-scores` | `GET /nhl/scores` | `date` (query string) | `ApiKeyAuth` | `NhlScoresResponse` |  |
| nhl | `nhl.seasons` | `nhl-seasons` | `GET /nhl/seasons` | none | `ApiKeyAuth` | `NhlSeasonsResponse` |  |
| nhl | `nhl.standings` | `nhl-standings` | `GET /nhl/standings` | `date` (query string) | `ApiKeyAuth` | `NhlStandingsResponse` |  |
| nhl | `nhl.standingsSeasons` | `nhl-standings-seasons` | `GET /nhl/standings/seasons` | none | `ApiKeyAuth` | `NhlStandingsSeasonsResponse` |  |
| nhl | `nhl.stats` | `nhl-stats` | `GET /nhl/stats` | `entity` (query "skater" \| "goalie" \| "team" required)<br>`report` (query string required)<br>`report_type` (query "season" \| "game")<br>`aggregate` (query boolean)<br>`season_from` (query string required)<br>`season_to` (query string)<br>`game_type` (query "2" \| "3")<br>`position` (query "C" \| "L" \| "R" \| "D" \| "F")<br>`nationality` (query string)<br>`shoots_catches` (query "L" \| "R")<br>`franchise_id` (query string)<br>`team_id` (query string)<br>`player_id` (query string)<br>`rookie` (query boolean)<br>`active` (query boolean)<br>`home_road` (query "H" \| "R")<br>`opponent_franchise_id` (query string)<br>`date_from` (query string)<br>`date_to` (query string)<br>`decision` (query "W" \| "L" \| "O")<br>`filter` (query Array<string>)<br>`sort` (query Array<string>)<br>`start` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `NhlStatsResponse` |  |
| nhl | `nhl.statsConfig` | `nhl-stats-config` | `GET /nhl/stats/config` | none | `ApiKeyAuth` | `NhlStatsConfigResponse` |  |
| nhl | `nhl.teams` | `nhl-teams` | `GET /nhl/teams` | none | `ApiKeyAuth` | `NhlTeamsResponse` |  |
