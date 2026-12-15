# Crawlora NHL API client for Java

The official Java client for Crawlora's hosted NHL API. It exposes 32 endpoints covering team schedules, rosters, scores, standings, game summaries, and player statistics. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-nhl</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-console) to get an API key.

```java
import net.crawlora.nhl.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.clubSchedule(Map.ofEntries(Map.entry("team", "TOR"), Map.entry("season", "20252026")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported NHL API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-nhl/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-nhl)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-java-api-docs)
