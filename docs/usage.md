# NHL API endpoint reference and client usage

This reference lists all 32 public NHL API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/nhl`, `crawlora-nhl`, and `crawlora-nhl` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape NHL locally; Crawlora is independent from and not endorsed by NHL or its owners.

The package tracks the public API contract revision `sha256:d100ca5e78a1fb44924936601e86b97f37c90165b7b4ccd759fa1beef194601d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `nhl`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `clubSchedule` | `club_schedule` | `nhl.club_schedule` | `GET /nhl/club-schedule` | `team` (query, required), `season` (query, optional), `month` (query, optional), `week` (query, optional) | Get NHL club schedule |
| `clubStats` | `club_stats` | `nhl.club_stats` | `GET /nhl/club-stats` | `team` (query, required), `season` (query, optional), `game_type` (query, optional; values: `2`, `3`) | Get NHL club season statistics |
| `clubStatsSeasons` | `club_stats_seasons` | `nhl.club_stats_seasons` | `GET /nhl/club-stats/seasons` | `team` (query, required) | List NHL club statistics seasons |
| `countries` | `countries` | `nhl.countries` | `GET /nhl/countries` | — | List NHL countries |
| `draftPicks` | `draft_picks` | `nhl.draft_picks` | `GET /nhl/draft/picks` | `year` (query, optional), `round` (query, optional) | Get NHL draft picks |
| `draftRankings` | `draft_rankings` | `nhl.draft_rankings` | `GET /nhl/draft/rankings` | `year` (query, optional), `category` (query, optional; values: `1`, `2`, `3`, `4`) | Get NHL draft rankings |
| `edgeGoalie` | `edge_goalie` | `nhl.edge_goalie` | `GET /nhl/edge/goalie` | `player_id` (query, required), `season` (query, optional), `game_type` (query, optional; values: `2`, `3`), `section` (query, optional; values: `detail`, `comparison`, `5v5`, `shot-location`, `save-percentage`) | Get NHL EDGE goalie detail |
| `edgeSkater` | `edge_skater` | `nhl.edge_skater` | `GET /nhl/edge/skater` | `player_id` (query, required), `season` (query, optional), `game_type` (query, optional; values: `2`, `3`), `section` (query, optional; values: `detail`, `comparison`, `shot-speed`, `skating-speed`, `skating-distance`, `zone-time`, `shot-location`) | Get NHL EDGE skater detail |
| `edgeTeam` | `edge_team` | `nhl.edge_team` | `GET /nhl/edge/team` | `team_id` (query, required), `season` (query, optional), `game_type` (query, optional; values: `2`, `3`), `section` (query, optional; values: `detail`, `comparison`, `zone-time`, `shot-speed`, `skating-speed`, `skating-distance`, `shot-location`) | Get NHL EDGE team detail |
| `gamecenterBoxscore` | `gamecenter_boxscore` | `nhl.gamecenter_boxscore` | `GET /nhl/gamecenter/boxscore` | `game_id` (query, required) | Get NHL game boxscore |
| `gamecenterLanding` | `gamecenter_landing` | `nhl.gamecenter_landing` | `GET /nhl/gamecenter/landing` | `game_id` (query, required) | Get NHL game summary |
| `gamecenterPlayByPlay` | `gamecenter_play_by_play` | `nhl.gamecenter_play_by_play` | `GET /nhl/gamecenter/play-by-play` | `game_id` (query, required) | Get NHL game play by play |
| `gamecenterRightRail` | `gamecenter_right_rail` | `nhl.gamecenter_right_rail` | `GET /nhl/gamecenter/right-rail` | `game_id` (query, required) | Get NHL game matchup context |
| `gamecenterShifts` | `gamecenter_shifts` | `nhl.gamecenter_shifts` | `GET /nhl/gamecenter/shifts` | `game_id` (query, required) | Get NHL game shift chart |
| `gamecenterStory` | `gamecenter_story` | `nhl.gamecenter_story` | `GET /nhl/gamecenter/story` | `game_id` (query, required) | Get NHL game story |
| `leadersGoalies` | `leaders_goalies` | `nhl.leaders_goalies` | `GET /nhl/leaders/goalies` | `season` (query, optional), `game_type` (query, optional; values: `2`, `3`), `categories` (query, optional; values: `goalsAgainstAverage`, `savePctg`, `shutouts`, `wins`), `limit` (query, optional) | Get NHL goalie leaders |
| `leadersSkaters` | `leaders_skaters` | `nhl.leaders_skaters` | `GET /nhl/leaders/skaters` | `season` (query, optional), `game_type` (query, optional; values: `2`, `3`), `categories` (query, optional; values: `assists`, `faceoffLeaders`, `goals`, `goalsPp`, `goalsSh`, `penaltyMins`, `plusMinus`, `points`, `toi`), `limit` (query, optional) | Get NHL skater leaders |
| `player` | `player` | `nhl.player` | `GET /nhl/player` | `player_id` (query, required) | Get NHL player |
| `playerGameLog` | `player_game_log` | `nhl.player_game_log` | `GET /nhl/player/game-log` | `player_id` (query, required), `season` (query, optional), `game_type` (query, optional; values: `2`, `3`) | Get NHL player game log |
| `playersSearch` | `players_search` | `nhl.players_search` | `GET /nhl/players/search` | `q` (query, required), `limit` (query, optional), `active` (query, optional; values: `true`, `false`) | Search NHL players by name |
| `playoffBracket` | `playoff_bracket` | `nhl.playoff_bracket` | `GET /nhl/playoff-bracket` | `year` (query, required) | Get NHL playoff bracket |
| `prospects` | `prospects` | `nhl.prospects` | `GET /nhl/prospects` | `team` (query, required) | Get NHL club prospects |
| `roster` | `roster` | `nhl.roster` | `GET /nhl/roster` | `team` (query, required), `season` (query, optional) | Get NHL team roster |
| `rosterSeasons` | `roster_seasons` | `nhl.roster_seasons` | `GET /nhl/roster/seasons` | `team` (query, required) | List NHL team roster seasons |
| `schedule` | `schedule` | `nhl.schedule` | `GET /nhl/schedule` | `date` (query, optional) | Get NHL schedule |
| `scores` | `scores` | `nhl.scores` | `GET /nhl/scores` | `date` (query, optional) | Get NHL scores |
| `seasons` | `seasons` | `nhl.seasons` | `GET /nhl/seasons` | — | List NHL seasons |
| `standings` | `standings` | `nhl.standings` | `GET /nhl/standings` | `date` (query, optional) | Get NHL standings |
| `standingsSeasons` | `standings_seasons` | `nhl.standings_seasons` | `GET /nhl/standings/seasons` | — | List NHL standings seasons |
| `stats` | `stats` | `nhl.stats` | `GET /nhl/stats` | `entity` (query, required; values: `skater`, `goalie`, `team`), `report` (query, required), `report_type` (query, optional; values: `season`, `game`), `aggregate` (query, optional), `season_from` (query, required), `season_to` (query, optional), `game_type` (query, optional; values: `2`, `3`), `position` (query, optional; values: `C`, `L`, `R`, `D`, `F`), `nationality` (query, optional), `shoots_catches` (query, optional; values: `L`, `R`), `franchise_id` (query, optional), `team_id` (query, optional), `player_id` (query, optional), `rookie` (query, optional), `active` (query, optional), `home_road` (query, optional; values: `H`, `R`), `opponent_franchise_id` (query, optional), `date_from` (query, optional), `date_to` (query, optional), `decision` (query, optional; values: `W`, `L`, `O`), `filter` (query, optional), `sort` (query, optional), `start` (query, optional), `limit` (query, optional) | Query NHL stats tables |
| `statsConfig` | `stats_config` | `nhl.stats_config` | `GET /nhl/stats/config` | — | List NHL stats reports |
| `teams` | `teams` | `nhl.teams` | `GET /nhl/teams` | — | List NHL teams |

## Client forms

- JavaScript: import `NHLClient` (also exported as `Client`) from `@crawlora-org/nhl`; use `new NHLClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `NHLClient` (also exported as `Client`) from `crawlora_nhl`; use `with NHLClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncNHLClient`, used with `async with` and `await`.
- Rust: add `crawlora-nhl` with Cargo; import `Client` and the generated operation parameter struct, then call `client.nhl.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-nhl/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
