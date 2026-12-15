# Crawlora NHL API client for PHP (`crawlora/nhl`)

This PHP package calls Crawlora's hosted NHL API at `https://api.crawlora.net/api/v1`. It exposes 32 endpoints covering team schedules, rosters, scores, standings, game summaries, and player statistics. It does not call or scrape NHL directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-pricing)

## Install

```sh
composer require crawlora/nhl
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Nhl\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("nhl-club-schedule", ['team' => 'TOR', 'season' => '20252026']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 32 API operations.

## Supported NHL API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-nhl). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md).
