# Crawlora NHL API client for Ruby (`crawlora-nhl`)

This Ruby gem calls Crawlora's hosted NHL API at `https://api.crawlora.net/api/v1`. It exposes 32 endpoints covering team schedules, rosters, scores, standings, game summaries, and player statistics; it does not call or scrape NHL directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-pricing)

## Install

```ruby
gem "crawlora-nhl"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/nhl"

client = Crawlora::Nhl::Client.new
result = client.request("nhl-club-schedule", JSON.parse("{\"team\": \"TOR\", \"season\": \"20252026\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 32 API operations.

```ruby
client = Crawlora::Nhl::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported NHL API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/nhl/club-schedule` | `nhl-club-schedule` | Get NHL club schedule |
| `GET` | `/nhl/club-stats` | `nhl-club-stats` | Get NHL club season statistics |
| `GET` | `/nhl/club-stats/seasons` | `nhl-club-stats-seasons` | List NHL club statistics seasons |
| `GET` | `/nhl/countries` | `nhl-countries` | List NHL countries |
| `GET` | `/nhl/draft/picks` | `nhl-draft-picks` | Get NHL draft picks |
| `GET` | `/nhl/draft/rankings` | `nhl-draft-rankings` | Get NHL draft rankings |
| `GET` | `/nhl/edge/goalie` | `nhl-edge-goalie` | Get NHL EDGE goalie detail |
| `GET` | `/nhl/edge/skater` | `nhl-edge-skater` | Get NHL EDGE skater detail |
| `GET` | `/nhl/edge/team` | `nhl-edge-team` | Get NHL EDGE team detail |
| `GET` | `/nhl/gamecenter/boxscore` | `nhl-gamecenter-boxscore` | Get NHL game boxscore |
| `GET` | `/nhl/gamecenter/landing` | `nhl-gamecenter-landing` | Get NHL game summary |
| `GET` | `/nhl/gamecenter/play-by-play` | `nhl-gamecenter-play-by-play` | Get NHL game play by play |
| `GET` | `/nhl/gamecenter/right-rail` | `nhl-gamecenter-right-rail` | Get NHL game matchup context |
| `GET` | `/nhl/gamecenter/shifts` | `nhl-gamecenter-shifts` | Get NHL game shift chart |
| `GET` | `/nhl/gamecenter/story` | `nhl-gamecenter-story` | Get NHL game story |
| `GET` | `/nhl/leaders/goalies` | `nhl-leaders-goalies` | Get NHL goalie leaders |
| `GET` | `/nhl/leaders/skaters` | `nhl-leaders-skaters` | Get NHL skater leaders |
| `GET` | `/nhl/player` | `nhl-player` | Get NHL player |
| `GET` | `/nhl/player/game-log` | `nhl-player-game-log` | Get NHL player game log |
| `GET` | `/nhl/players/search` | `nhl-players-search` | Search NHL players by name |
| `GET` | `/nhl/playoff-bracket` | `nhl-playoff-bracket` | Get NHL playoff bracket |
| `GET` | `/nhl/prospects` | `nhl-prospects` | Get NHL club prospects |
| `GET` | `/nhl/roster` | `nhl-roster` | Get NHL team roster |
| `GET` | `/nhl/roster/seasons` | `nhl-roster-seasons` | List NHL team roster seasons |
| `GET` | `/nhl/schedule` | `nhl-schedule` | Get NHL schedule |
| `GET` | `/nhl/scores` | `nhl-scores` | Get NHL scores |
| `GET` | `/nhl/seasons` | `nhl-seasons` | List NHL seasons |
| `GET` | `/nhl/standings` | `nhl-standings` | Get NHL standings |
| `GET` | `/nhl/standings/seasons` | `nhl-standings-seasons` | List NHL standings seasons |
| `GET` | `/nhl/stats` | `nhl-stats` | Query NHL stats tables |
| `GET` | `/nhl/stats/config` | `nhl-stats-config` | List NHL stats reports |
| `GET` | `/nhl/teams` | `nhl-teams` | List NHL teams |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-nhl) for account setup, the API operation reference, and release history.
