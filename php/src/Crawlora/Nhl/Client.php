<?php

declare(strict_types=1);

namespace Crawlora\Nhl;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'nhl';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 32;
    public const OPERATION_IDS = ["nhl-club-schedule", "nhl-club-stats", "nhl-club-stats-seasons", "nhl-countries", "nhl-draft-picks", "nhl-draft-rankings", "nhl-edge-goalie", "nhl-edge-skater", "nhl-edge-team", "nhl-gamecenter-boxscore", "nhl-gamecenter-landing", "nhl-gamecenter-play-by-play", "nhl-gamecenter-right-rail", "nhl-gamecenter-shifts", "nhl-gamecenter-story", "nhl-leaders-goalies", "nhl-leaders-skaters", "nhl-player", "nhl-player-game-log", "nhl-players-search", "nhl-playoff-bracket", "nhl-prospects", "nhl-roster", "nhl-roster-seasons", "nhl-schedule", "nhl-scores", "nhl-seasons", "nhl-standings", "nhl-standings-seasons", "nhl-stats", "nhl-stats-config", "nhl-teams"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"nhl-club-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-schedule", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID for the full season schedule; exclusive with month and week", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "Calendar month YYYY-MM or now; exclusive with season and week", "in": "query", "name": "month", "type": "string", "x-example": "2025-12"}, {"description": "Week start date YYYY-MM-DD or now; exclusive with season and month", "in": "query", "name": "week", "type": "string", "x-example": "2025-12-01"}], "path": "/nhl/club-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "month", "type": "string"}, {"in": "query", "name": "week", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-club-stats": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-stats", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "path": "/nhl/club-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-club-stats-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-stats-seasons", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/club-stats/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-countries": {"bodyParam": null, "bodyRequired": false, "id": "nhl-countries", "method": "GET", "params": [], "path": "/nhl/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-draft-picks": {"bodyParam": null, "bodyRequired": false, "id": "nhl-draft-picks", "method": "GET", "params": [{"description": "Draft year, 1979 onward", "in": "query", "name": "year", "type": "string", "x-example": "2025"}, {"description": "Round number from selectableRounds, or all (default); requires year", "in": "query", "name": "round", "type": "string", "x-example": "1"}], "path": "/nhl/draft/picks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "round", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-draft-rankings": {"bodyParam": null, "bodyRequired": false, "id": "nhl-draft-rankings", "method": "GET", "params": [{"description": "Draft year, 2008 onward", "in": "query", "name": "year", "type": "string", "x-example": "2026"}, {"description": "1 North American skaters (default), 2 international skaters, 3 North American goalies, 4 international goalies; requires year", "enum": ["1", "2", "3", "4"], "in": "query", "name": "category", "type": "string"}], "path": "/nhl/draft/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "string"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-goalie": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-goalie", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8479361"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, 5v5, shot-location or save-percentage", "enum": ["detail", "comparison", "5v5", "shot-location", "save-percentage"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/goalie", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "5v5", "shot-location", "save-percentage"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-skater": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-skater", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, shot-speed, skating-speed, skating-distance, zone-time or shot-location", "enum": ["detail", "comparison", "shot-speed", "skating-speed", "skating-distance", "zone-time", "shot-location"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/skater", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "shot-speed", "skating-speed", "skating-distance", "zone-time", "shot-location"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-team": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-team", "method": "GET", "params": [{"description": "Numeric NHL team ID (nhl-teams id)", "in": "query", "name": "team_id", "required": true, "type": "string", "x-example": "22"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, zone-time, shot-speed, skating-speed, skating-distance or shot-location", "enum": ["detail", "comparison", "zone-time", "shot-speed", "skating-speed", "skating-distance", "shot-location"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "zone-time", "shot-speed", "skating-speed", "skating-distance", "shot-location"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-boxscore": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-boxscore", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/boxscore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-landing": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-landing", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/landing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-play-by-play": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-play-by-play", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/play-by-play", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-right-rail": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-right-rail", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/right-rail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-shifts": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-shifts", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/shifts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-story": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-story", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2025020262"}], "path": "/nhl/gamecenter/story", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-leaders-goalies": {"bodyParam": null, "bodyRequired": false, "id": "nhl-leaders-goalies", "method": "GET", "params": [{"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "description": "Leader categories; omit for all", "in": "query", "items": {"enum": ["goalsAgainstAverage", "savePctg", "shutouts", "wins"], "type": "string"}, "name": "categories", "type": "array"}, {"description": "Rows per category, 1-100 (upstream default 5)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/leaders/goalies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "enum": ["goalsAgainstAverage", "savePctg", "shutouts", "wins"], "in": "query", "name": "categories", "type": "array"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-leaders-skaters": {"bodyParam": null, "bodyRequired": false, "id": "nhl-leaders-skaters", "method": "GET", "params": [{"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "description": "Leader categories; omit for all", "in": "query", "items": {"enum": ["assists", "faceoffLeaders", "goals", "goalsPp", "goalsSh", "penaltyMins", "plusMinus", "points", "toi"], "type": "string"}, "name": "categories", "type": "array"}, {"description": "Rows per category, 1-100 (upstream default 5)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/leaders/skaters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "enum": ["assists", "faceoffLeaders", "goals", "goalsPp", "goalsSh", "penaltyMins", "plusMinus", "points", "toi"], "in": "query", "name": "categories", "type": "array"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-player": {"bodyParam": null, "bodyRequired": false, "id": "nhl-player", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}], "path": "/nhl/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-player-game-log": {"bodyParam": null, "bodyRequired": false, "id": "nhl-player-game-log", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "path": "/nhl/player/game-log", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-players-search": {"bodyParam": null, "bodyRequired": false, "id": "nhl-players-search", "method": "GET", "params": [{"description": "Player name text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "mcdavid"}, {"description": "Players to return, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "true for active players only, false for retired players only", "enum": ["true", "false"], "in": "query", "name": "active", "type": "string"}], "path": "/nhl/players/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "active", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-playoff-bracket": {"bodyParam": null, "bodyRequired": false, "id": "nhl-playoff-bracket", "method": "GET", "params": [{"description": "Four-digit year the playoffs end, 1918 onward", "in": "query", "name": "year", "required": true, "type": "string", "x-example": "2026"}], "path": "/nhl/playoff-bracket", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-prospects": {"bodyParam": null, "bodyRequired": false, "id": "nhl-prospects", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/prospects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-roster": {"bodyParam": null, "bodyRequired": false, "id": "nhl-roster", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID; defaults to the current roster", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}], "path": "/nhl/roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-roster-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-roster-seasons", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/roster/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nhl-schedule", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-06"}], "path": "/nhl/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-scores": {"bodyParam": null, "bodyRequired": false, "id": "nhl-scores", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-25"}], "path": "/nhl/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-seasons", "method": "GET", "params": [], "path": "/nhl/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-standings": {"bodyParam": null, "bodyRequired": false, "id": "nhl-standings", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-06"}], "path": "/nhl/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-standings-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-standings-seasons", "method": "GET", "params": [], "path": "/nhl/standings/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-stats": {"bodyParam": null, "bodyRequired": false, "id": "nhl-stats", "method": "GET", "params": [{"description": "skater, goalie or team", "enum": ["skater", "goalie", "team"], "in": "query", "name": "entity", "required": true, "type": "string", "x-example": "skater"}, {"description": "Report name from nhl-stats-config", "in": "query", "name": "report", "required": true, "type": "string", "x-example": "summary"}, {"description": "season (default) or game rows", "enum": ["season", "game"], "in": "query", "name": "report_type", "type": "string"}, {"description": "Sum rows across the season range / games", "in": "query", "name": "aggregate", "type": "boolean"}, {"description": "First 8-digit season ID", "in": "query", "name": "season_from", "required": true, "type": "string", "x-example": "20252026"}, {"description": "Last 8-digit season ID; defaults to season_from", "in": "query", "name": "season_to", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "Skater position; F = all forwards", "enum": ["C", "L", "R", "D", "F"], "in": "query", "name": "position", "type": "string"}, {"description": "Three-letter nationality code (nhl-countries)", "in": "query", "name": "nationality", "type": "string", "x-example": "SWE"}, {"description": "Handedness", "enum": ["L", "R"], "in": "query", "name": "shoots_catches", "type": "string"}, {"description": "Franchise ID (nhl-teams franchiseId)", "in": "query", "name": "franchise_id", "type": "string", "x-example": "25"}, {"description": "Team ID (nhl-teams id)", "in": "query", "name": "team_id", "type": "string", "x-example": "22"}, {"description": "7-digit player ID", "in": "query", "name": "player_id", "type": "string", "x-example": "8478402"}, {"description": "Rookies only (skater, goalie)", "in": "query", "name": "rookie", "type": "boolean"}, {"description": "Active players only (skater, goalie)", "in": "query", "name": "active", "type": "boolean"}, {"description": "Home or road games (report_type=game)", "enum": ["H", "R"], "in": "query", "name": "home_road", "type": "string"}, {"description": "Opponent franchise ID (report_type=game)", "in": "query", "name": "opponent_franchise_id", "type": "string", "x-example": "10"}, {"description": "First game date YYYY-MM-DD (report_type=game)", "in": "query", "name": "date_from", "type": "string", "x-example": "2025-12-01"}, {"description": "Last game date YYYY-MM-DD, inclusive (report_type=game)", "in": "query", "name": "date_to", "type": "string", "x-example": "2025-12-31"}, {"description": "Goalie decision (goalie, report_type=game)", "enum": ["W", "L", "O"], "in": "query", "name": "decision", "type": "string"}, {"collectionFormat": "multi", "description": "Stat filter field,operator,value; operator eq, gt, gte, lt or lte", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "goals,gte,20"}, {"collectionFormat": "multi", "description": "Sort property or property,direction (asc or desc, default desc), up to 5", "in": "query", "items": {"type": "string"}, "name": "sort", "type": "array", "x-example": "points,desc"}, {"description": "Zero-based row offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"description": "Page size 1-100 (default 50)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["skater", "goalie", "team"], "in": "query", "name": "entity", "required": true, "type": "string"}, {"in": "query", "name": "report", "required": true, "type": "string"}, {"enum": ["season", "game"], "in": "query", "name": "report_type", "type": "string"}, {"in": "query", "name": "aggregate", "type": "boolean"}, {"in": "query", "name": "season_from", "required": true, "type": "string"}, {"in": "query", "name": "season_to", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["C", "L", "R", "D", "F"], "in": "query", "name": "position", "type": "string"}, {"in": "query", "name": "nationality", "type": "string"}, {"enum": ["L", "R"], "in": "query", "name": "shoots_catches", "type": "string"}, {"in": "query", "name": "franchise_id", "type": "string"}, {"in": "query", "name": "team_id", "type": "string"}, {"in": "query", "name": "player_id", "type": "string"}, {"in": "query", "name": "rookie", "type": "boolean"}, {"in": "query", "name": "active", "type": "boolean"}, {"enum": ["H", "R"], "in": "query", "name": "home_road", "type": "string"}, {"in": "query", "name": "opponent_franchise_id", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"enum": ["W", "L", "O"], "in": "query", "name": "decision", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "sort", "type": "array"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-stats-config": {"bodyParam": null, "bodyRequired": false, "id": "nhl-stats-config", "method": "GET", "params": [], "path": "/nhl/stats/config", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-teams": {"bodyParam": null, "bodyRequired": false, "id": "nhl-teams", "method": "GET", "params": [], "path": "/nhl/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-nhl-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function club_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-club-schedule", $params, $responseType);
    }
    public function club_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-club-stats", $params, $responseType);
    }
    public function club_stats_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-club-stats-seasons", $params, $responseType);
    }
    public function countries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-countries", $params, $responseType);
    }
    public function draft_picks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-draft-picks", $params, $responseType);
    }
    public function draft_rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-draft-rankings", $params, $responseType);
    }
    public function edge_goalie(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-edge-goalie", $params, $responseType);
    }
    public function edge_skater(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-edge-skater", $params, $responseType);
    }
    public function edge_team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-edge-team", $params, $responseType);
    }
    public function gamecenter_boxscore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-boxscore", $params, $responseType);
    }
    public function gamecenter_landing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-landing", $params, $responseType);
    }
    public function gamecenter_play_by_play(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-play-by-play", $params, $responseType);
    }
    public function gamecenter_right_rail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-right-rail", $params, $responseType);
    }
    public function gamecenter_shifts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-shifts", $params, $responseType);
    }
    public function gamecenter_story(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-gamecenter-story", $params, $responseType);
    }
    public function leaders_goalies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-leaders-goalies", $params, $responseType);
    }
    public function leaders_skaters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-leaders-skaters", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-player", $params, $responseType);
    }
    public function player_game_log(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-player-game-log", $params, $responseType);
    }
    public function players_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-players-search", $params, $responseType);
    }
    public function playoff_bracket(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-playoff-bracket", $params, $responseType);
    }
    public function prospects(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-prospects", $params, $responseType);
    }
    public function roster(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-roster", $params, $responseType);
    }
    public function roster_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-roster-seasons", $params, $responseType);
    }
    public function schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-schedule", $params, $responseType);
    }
    public function scores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-scores", $params, $responseType);
    }
    public function seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-seasons", $params, $responseType);
    }
    public function standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-standings", $params, $responseType);
    }
    public function standings_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-standings-seasons", $params, $responseType);
    }
    public function stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-stats", $params, $responseType);
    }
    public function stats_config(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-stats-config", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nhl-teams", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
