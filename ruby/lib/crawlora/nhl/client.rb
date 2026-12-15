require "json"
require "net/http"
require "uri"

module Crawlora
  module Nhl
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"nhl-club-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-schedule", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID for the full season schedule; exclusive with month and week", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "Calendar month YYYY-MM or now; exclusive with season and week", "in": "query", "name": "month", "type": "string", "x-example": "2025-12"}, {"description": "Week start date YYYY-MM-DD or now; exclusive with season and month", "in": "query", "name": "week", "type": "string", "x-example": "2025-12-01"}], "path": "/nhl/club-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "month", "type": "string"}, {"in": "query", "name": "week", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-club-stats": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-stats", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "path": "/nhl/club-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-club-stats-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-club-stats-seasons", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/club-stats/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-countries": {"bodyParam": null, "bodyRequired": false, "id": "nhl-countries", "method": "GET", "params": [], "path": "/nhl/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-draft-picks": {"bodyParam": null, "bodyRequired": false, "id": "nhl-draft-picks", "method": "GET", "params": [{"description": "Draft year, 1979 onward", "in": "query", "name": "year", "type": "string", "x-example": "2025"}, {"description": "Round number from selectableRounds, or all (default); requires year", "in": "query", "name": "round", "type": "string", "x-example": "1"}], "path": "/nhl/draft/picks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "round", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-draft-rankings": {"bodyParam": null, "bodyRequired": false, "id": "nhl-draft-rankings", "method": "GET", "params": [{"description": "Draft year, 2008 onward", "in": "query", "name": "year", "type": "string", "x-example": "2026"}, {"description": "1 North American skaters (default), 2 international skaters, 3 North American goalies, 4 international goalies; requires year", "enum": ["1", "2", "3", "4"], "in": "query", "name": "category", "type": "string"}], "path": "/nhl/draft/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "string"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-goalie": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-goalie", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8479361"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, 5v5, shot-location or save-percentage", "enum": ["detail", "comparison", "5v5", "shot-location", "save-percentage"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/goalie", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "5v5", "shot-location", "save-percentage"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-skater": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-skater", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, shot-speed, skating-speed, skating-distance, zone-time or shot-location", "enum": ["detail", "comparison", "shot-speed", "skating-speed", "skating-distance", "zone-time", "shot-location"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/skater", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "shot-speed", "skating-speed", "skating-distance", "zone-time", "shot-location"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-edge-team": {"bodyParam": null, "bodyRequired": false, "id": "nhl-edge-team", "method": "GET", "params": [{"description": "Numeric NHL team ID (nhl-teams id)", "in": "query", "name": "team_id", "required": true, "type": "string", "x-example": "22"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "EDGE resource: detail (default), comparison, zone-time, shot-speed, skating-speed, skating-distance or shot-location", "enum": ["detail", "comparison", "zone-time", "shot-speed", "skating-speed", "skating-distance", "shot-location"], "in": "query", "name": "section", "type": "string"}], "path": "/nhl/edge/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["detail", "comparison", "zone-time", "shot-speed", "skating-speed", "skating-distance", "shot-location"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-boxscore": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-boxscore", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/boxscore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-landing": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-landing", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/landing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-play-by-play": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-play-by-play", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/play-by-play", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-right-rail": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-right-rail", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/right-rail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-shifts": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-shifts", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2026020262"}], "path": "/nhl/gamecenter/shifts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-gamecenter-story": {"bodyParam": null, "bodyRequired": false, "id": "nhl-gamecenter-story", "method": "GET", "params": [{"description": "10-digit NHL game ID", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "2025020262"}], "path": "/nhl/gamecenter/story", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-leaders-goalies": {"bodyParam": null, "bodyRequired": false, "id": "nhl-leaders-goalies", "method": "GET", "params": [{"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "description": "Leader categories; omit for all", "in": "query", "items": {"enum": ["goalsAgainstAverage", "savePctg", "shutouts", "wins"], "type": "string"}, "name": "categories", "type": "array"}, {"description": "Rows per category, 1-100 (upstream default 5)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/leaders/goalies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "enum": ["goalsAgainstAverage", "savePctg", "shutouts", "wins"], "in": "query", "name": "categories", "type": "array"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-leaders-skaters": {"bodyParam": null, "bodyRequired": false, "id": "nhl-leaders-skaters", "method": "GET", "params": [{"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "description": "Leader categories; omit for all", "in": "query", "items": {"enum": ["assists", "faceoffLeaders", "goals", "goalsPp", "goalsSh", "penaltyMins", "plusMinus", "points", "toi"], "type": "string"}, "name": "categories", "type": "array"}, {"description": "Rows per category, 1-100 (upstream default 5)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/leaders/skaters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"collectionFormat": "multi", "enum": ["assists", "faceoffLeaders", "goals", "goalsPp", "goalsSh", "penaltyMins", "plusMinus", "points", "toi"], "in": "query", "name": "categories", "type": "array"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-player": {"bodyParam": null, "bodyRequired": false, "id": "nhl-player", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}], "path": "/nhl/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-player-game-log": {"bodyParam": null, "bodyRequired": false, "id": "nhl-player-game-log", "method": "GET", "params": [{"description": "7-digit NHL player ID", "in": "query", "name": "player_id", "required": true, "type": "string", "x-example": "8478402"}, {"description": "8-digit season ID; defaults to the current season", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs; requires season", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "path": "/nhl/player/game-log", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-players-search": {"bodyParam": null, "bodyRequired": false, "id": "nhl-players-search", "method": "GET", "params": [{"description": "Player name text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "mcdavid"}, {"description": "Players to return, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "true for active players only, false for retired players only", "enum": ["true", "false"], "in": "query", "name": "active", "type": "string"}], "path": "/nhl/players/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "active", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-playoff-bracket": {"bodyParam": null, "bodyRequired": false, "id": "nhl-playoff-bracket", "method": "GET", "params": [{"description": "Four-digit year the playoffs end, 1918 onward", "in": "query", "name": "year", "required": true, "type": "string", "x-example": "2026"}], "path": "/nhl/playoff-bracket", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-prospects": {"bodyParam": null, "bodyRequired": false, "id": "nhl-prospects", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/prospects", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-roster": {"bodyParam": null, "bodyRequired": false, "id": "nhl-roster", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}, {"description": "8-digit season ID; defaults to the current roster", "in": "query", "name": "season", "type": "string", "x-example": "20252026"}], "path": "/nhl/roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-roster-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-roster-seasons", "method": "GET", "params": [{"description": "Three-letter team tri-code", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "EDM"}], "path": "/nhl/roster/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nhl-schedule", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-06"}], "path": "/nhl/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-scores": {"bodyParam": null, "bodyRequired": false, "id": "nhl-scores", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-25"}], "path": "/nhl/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-seasons", "method": "GET", "params": [], "path": "/nhl/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-standings": {"bodyParam": null, "bodyRequired": false, "id": "nhl-standings", "method": "GET", "params": [{"description": "ISO date (YYYY-MM-DD); defaults to now", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-06"}], "path": "/nhl/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "nhl-standings-seasons": {"bodyParam": null, "bodyRequired": false, "id": "nhl-standings-seasons", "method": "GET", "params": [], "path": "/nhl/standings/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-stats": {"bodyParam": null, "bodyRequired": false, "id": "nhl-stats", "method": "GET", "params": [{"description": "skater, goalie or team", "enum": ["skater", "goalie", "team"], "in": "query", "name": "entity", "required": true, "type": "string", "x-example": "skater"}, {"description": "Report name from nhl-stats-config", "in": "query", "name": "report", "required": true, "type": "string", "x-example": "summary"}, {"description": "season (default) or game rows", "enum": ["season", "game"], "in": "query", "name": "report_type", "type": "string"}, {"description": "Sum rows across the season range / games", "in": "query", "name": "aggregate", "type": "boolean"}, {"description": "First 8-digit season ID", "in": "query", "name": "season_from", "required": true, "type": "string", "x-example": "20252026"}, {"description": "Last 8-digit season ID; defaults to season_from", "in": "query", "name": "season_to", "type": "string", "x-example": "20252026"}, {"description": "2 regular season (default) or 3 playoffs", "enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"description": "Skater position; F = all forwards", "enum": ["C", "L", "R", "D", "F"], "in": "query", "name": "position", "type": "string"}, {"description": "Three-letter nationality code (nhl-countries)", "in": "query", "name": "nationality", "type": "string", "x-example": "SWE"}, {"description": "Handedness", "enum": ["L", "R"], "in": "query", "name": "shoots_catches", "type": "string"}, {"description": "Franchise ID (nhl-teams franchiseId)", "in": "query", "name": "franchise_id", "type": "string", "x-example": "25"}, {"description": "Team ID (nhl-teams id)", "in": "query", "name": "team_id", "type": "string", "x-example": "22"}, {"description": "7-digit player ID", "in": "query", "name": "player_id", "type": "string", "x-example": "8478402"}, {"description": "Rookies only (skater, goalie)", "in": "query", "name": "rookie", "type": "boolean"}, {"description": "Active players only (skater, goalie)", "in": "query", "name": "active", "type": "boolean"}, {"description": "Home or road games (report_type=game)", "enum": ["H", "R"], "in": "query", "name": "home_road", "type": "string"}, {"description": "Opponent franchise ID (report_type=game)", "in": "query", "name": "opponent_franchise_id", "type": "string", "x-example": "10"}, {"description": "First game date YYYY-MM-DD (report_type=game)", "in": "query", "name": "date_from", "type": "string", "x-example": "2025-12-01"}, {"description": "Last game date YYYY-MM-DD, inclusive (report_type=game)", "in": "query", "name": "date_to", "type": "string", "x-example": "2025-12-31"}, {"description": "Goalie decision (goalie, report_type=game)", "enum": ["W", "L", "O"], "in": "query", "name": "decision", "type": "string"}, {"collectionFormat": "multi", "description": "Stat filter field,operator,value; operator eq, gt, gte, lt or lte", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "goals,gte,20"}, {"collectionFormat": "multi", "description": "Sort property or property,direction (asc or desc, default desc), up to 5", "in": "query", "items": {"type": "string"}, "name": "sort", "type": "array", "x-example": "points,desc"}, {"description": "Zero-based row offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"description": "Page size 1-100 (default 50)", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/nhl/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["skater", "goalie", "team"], "in": "query", "name": "entity", "required": true, "type": "string"}, {"in": "query", "name": "report", "required": true, "type": "string"}, {"enum": ["season", "game"], "in": "query", "name": "report_type", "type": "string"}, {"in": "query", "name": "aggregate", "type": "boolean"}, {"in": "query", "name": "season_from", "required": true, "type": "string"}, {"in": "query", "name": "season_to", "type": "string"}, {"enum": ["2", "3"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["C", "L", "R", "D", "F"], "in": "query", "name": "position", "type": "string"}, {"in": "query", "name": "nationality", "type": "string"}, {"enum": ["L", "R"], "in": "query", "name": "shoots_catches", "type": "string"}, {"in": "query", "name": "franchise_id", "type": "string"}, {"in": "query", "name": "team_id", "type": "string"}, {"in": "query", "name": "player_id", "type": "string"}, {"in": "query", "name": "rookie", "type": "boolean"}, {"in": "query", "name": "active", "type": "boolean"}, {"enum": ["H", "R"], "in": "query", "name": "home_road", "type": "string"}, {"in": "query", "name": "opponent_franchise_id", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"enum": ["W", "L", "O"], "in": "query", "name": "decision", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "sort", "type": "array"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nhl-stats-config": {"bodyParam": null, "bodyRequired": false, "id": "nhl-stats-config", "method": "GET", "params": [], "path": "/nhl/stats/config", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nhl-teams": {"bodyParam": null, "bodyRequired": false, "id": "nhl-teams", "method": "GET", "params": [], "path": "/nhl/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["nhl-club-schedule", "nhl-club-stats", "nhl-club-stats-seasons", "nhl-countries", "nhl-draft-picks", "nhl-draft-rankings", "nhl-edge-goalie", "nhl-edge-skater", "nhl-edge-team", "nhl-gamecenter-boxscore", "nhl-gamecenter-landing", "nhl-gamecenter-play-by-play", "nhl-gamecenter-right-rail", "nhl-gamecenter-shifts", "nhl-gamecenter-story", "nhl-leaders-goalies", "nhl-leaders-skaters", "nhl-player", "nhl-player-game-log", "nhl-players-search", "nhl-playoff-bracket", "nhl-prospects", "nhl-roster", "nhl-roster-seasons", "nhl-schedule", "nhl-scores", "nhl-seasons", "nhl-standings", "nhl-standings-seasons", "nhl-stats", "nhl-stats-config", "nhl-teams"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-nhl-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('club_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-club-schedule', params, response_type: response_type)
      end
      define_method('club_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-club-stats', params, response_type: response_type)
      end
      define_method('club_stats_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-club-stats-seasons', params, response_type: response_type)
      end
      define_method('countries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-countries', params, response_type: response_type)
      end
      define_method('draft_picks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-draft-picks', params, response_type: response_type)
      end
      define_method('draft_rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-draft-rankings', params, response_type: response_type)
      end
      define_method('edge_goalie') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-edge-goalie', params, response_type: response_type)
      end
      define_method('edge_skater') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-edge-skater', params, response_type: response_type)
      end
      define_method('edge_team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-edge-team', params, response_type: response_type)
      end
      define_method('gamecenter_boxscore') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-boxscore', params, response_type: response_type)
      end
      define_method('gamecenter_landing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-landing', params, response_type: response_type)
      end
      define_method('gamecenter_play_by_play') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-play-by-play', params, response_type: response_type)
      end
      define_method('gamecenter_right_rail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-right-rail', params, response_type: response_type)
      end
      define_method('gamecenter_shifts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-shifts', params, response_type: response_type)
      end
      define_method('gamecenter_story') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-gamecenter-story', params, response_type: response_type)
      end
      define_method('leaders_goalies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-leaders-goalies', params, response_type: response_type)
      end
      define_method('leaders_skaters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-leaders-skaters', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-player', params, response_type: response_type)
      end
      define_method('player_game_log') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-player-game-log', params, response_type: response_type)
      end
      define_method('players_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-players-search', params, response_type: response_type)
      end
      define_method('playoff_bracket') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-playoff-bracket', params, response_type: response_type)
      end
      define_method('prospects') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-prospects', params, response_type: response_type)
      end
      define_method('roster') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-roster', params, response_type: response_type)
      end
      define_method('roster_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-roster-seasons', params, response_type: response_type)
      end
      define_method('schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-schedule', params, response_type: response_type)
      end
      define_method('scores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-scores', params, response_type: response_type)
      end
      define_method('seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-seasons', params, response_type: response_type)
      end
      define_method('standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-standings', params, response_type: response_type)
      end
      define_method('standings_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-standings-seasons', params, response_type: response_type)
      end
      define_method('stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-stats', params, response_type: response_type)
      end
      define_method('stats_config') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-stats-config', params, response_type: response_type)
      end
      define_method('teams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nhl-teams', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
