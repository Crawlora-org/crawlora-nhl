# @crawlora-org/nhl — NHL API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted NHL API.
It exposes 32 API endpoints for team schedules, rosters, scores, standings, game summaries, and player statistics through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-homepage). It does not run a browser or scrape NHL locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by NHL or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-pricing)

## Install

```sh
npm install @crawlora-org/nhl
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { NHLClient } from "@crawlora-org/nhl";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new NHLClient({ apiKey });
const result1 = await client.clubSchedule({ team: "TOR", season: "20252026" });
console.log(result1);
const result2 = await client.player({ player_id: "8478402" });
console.log(result2);
```

The client also exports `Client` as an alias for `NHLClient`. Operation
methods are available directly in camelCase and through the `nhl`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-nhl/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported NHL API endpoints

This package exposes each route below as a direct method and through the `nhl` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
