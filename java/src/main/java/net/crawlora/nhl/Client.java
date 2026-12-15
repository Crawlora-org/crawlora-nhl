package net.crawlora.nhl;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the NHL endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 32;
    public static final List<String> OPERATION_IDS = List.of(
            "nhl-club-schedule",
            "nhl-club-stats",
            "nhl-club-stats-seasons",
            "nhl-countries",
            "nhl-draft-picks",
            "nhl-draft-rankings",
            "nhl-edge-goalie",
            "nhl-edge-skater",
            "nhl-edge-team",
            "nhl-gamecenter-boxscore",
            "nhl-gamecenter-landing",
            "nhl-gamecenter-play-by-play",
            "nhl-gamecenter-right-rail",
            "nhl-gamecenter-shifts",
            "nhl-gamecenter-story",
            "nhl-leaders-goalies",
            "nhl-leaders-skaters",
            "nhl-player",
            "nhl-player-game-log",
            "nhl-players-search",
            "nhl-playoff-bracket",
            "nhl-prospects",
            "nhl-roster",
            "nhl-roster-seasons",
            "nhl-schedule",
            "nhl-scores",
            "nhl-seasons",
            "nhl-standings",
            "nhl-standings-seasons",
            "nhl-stats",
            "nhl-stats-config",
            "nhl-teams"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("nhl-club-schedule", new Operation("nhl-club-schedule", "GET", "/nhl/club-schedule", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "string", List.of(), "csv")), Map.entry("week", new Param("week", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-club-stats", new Operation("nhl-club-stats", "GET", "/nhl/club-stats", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv"))), List.of("application/json")));
        operations.put("nhl-club-stats-seasons", new Operation("nhl-club-stats-seasons", "GET", "/nhl/club-stats/seasons", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-countries", new Operation("nhl-countries", "GET", "/nhl/countries", Map.of(), List.of("application/json")));
        operations.put("nhl-draft-picks", new Operation("nhl-draft-picks", "GET", "/nhl/draft/picks", Map.ofEntries(Map.entry("year", new Param("year", "query", false, "string", List.of(), "csv")), Map.entry("round", new Param("round", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-draft-rankings", new Operation("nhl-draft-rankings", "GET", "/nhl/draft/rankings", Map.ofEntries(Map.entry("year", new Param("year", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("1", "2", "3", "4"), "csv"))), List.of("application/json")));
        operations.put("nhl-edge-goalie", new Operation("nhl-edge-goalie", "GET", "/nhl/edge/goalie", Map.ofEntries(Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("section", new Param("section", "query", false, "string", List.of("detail", "comparison", "5v5", "shot-location", "save-percentage"), "csv"))), List.of("application/json")));
        operations.put("nhl-edge-skater", new Operation("nhl-edge-skater", "GET", "/nhl/edge/skater", Map.ofEntries(Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("section", new Param("section", "query", false, "string", List.of("detail", "comparison", "shot-speed", "skating-speed", "skating-distance", "zone-time", "shot-location"), "csv"))), List.of("application/json")));
        operations.put("nhl-edge-team", new Operation("nhl-edge-team", "GET", "/nhl/edge/team", Map.ofEntries(Map.entry("team_id", new Param("team_id", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("section", new Param("section", "query", false, "string", List.of("detail", "comparison", "zone-time", "shot-speed", "skating-speed", "skating-distance", "shot-location"), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-boxscore", new Operation("nhl-gamecenter-boxscore", "GET", "/nhl/gamecenter/boxscore", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-landing", new Operation("nhl-gamecenter-landing", "GET", "/nhl/gamecenter/landing", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-play-by-play", new Operation("nhl-gamecenter-play-by-play", "GET", "/nhl/gamecenter/play-by-play", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-right-rail", new Operation("nhl-gamecenter-right-rail", "GET", "/nhl/gamecenter/right-rail", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-shifts", new Operation("nhl-gamecenter-shifts", "GET", "/nhl/gamecenter/shifts", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-gamecenter-story", new Operation("nhl-gamecenter-story", "GET", "/nhl/gamecenter/story", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-leaders-goalies", new Operation("nhl-leaders-goalies", "GET", "/nhl/leaders/goalies", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("categories", new Param("categories", "query", false, "array", List.of("goalsAgainstAverage", "savePctg", "shutouts", "wins"), "multi")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-leaders-skaters", new Operation("nhl-leaders-skaters", "GET", "/nhl/leaders/skaters", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("categories", new Param("categories", "query", false, "array", List.of("assists", "faceoffLeaders", "goals", "goalsPp", "goalsSh", "penaltyMins", "plusMinus", "points", "toi"), "multi")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-player", new Operation("nhl-player", "GET", "/nhl/player", Map.ofEntries(Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-player-game-log", new Operation("nhl-player-game-log", "GET", "/nhl/player/game-log", Map.ofEntries(Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv"))), List.of("application/json")));
        operations.put("nhl-players-search", new Operation("nhl-players-search", "GET", "/nhl/players/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("active", new Param("active", "query", false, "string", List.of("true", "false"), "csv"))), List.of("application/json")));
        operations.put("nhl-playoff-bracket", new Operation("nhl-playoff-bracket", "GET", "/nhl/playoff-bracket", Map.ofEntries(Map.entry("year", new Param("year", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-prospects", new Operation("nhl-prospects", "GET", "/nhl/prospects", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-roster", new Operation("nhl-roster", "GET", "/nhl/roster", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-roster-seasons", new Operation("nhl-roster-seasons", "GET", "/nhl/roster/seasons", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-schedule", new Operation("nhl-schedule", "GET", "/nhl/schedule", Map.ofEntries(Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-scores", new Operation("nhl-scores", "GET", "/nhl/scores", Map.ofEntries(Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-seasons", new Operation("nhl-seasons", "GET", "/nhl/seasons", Map.of(), List.of("application/json")));
        operations.put("nhl-standings", new Operation("nhl-standings", "GET", "/nhl/standings", Map.ofEntries(Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-standings-seasons", new Operation("nhl-standings-seasons", "GET", "/nhl/standings/seasons", Map.of(), List.of("application/json")));
        operations.put("nhl-stats", new Operation("nhl-stats", "GET", "/nhl/stats", Map.ofEntries(Map.entry("entity", new Param("entity", "query", true, "string", List.of("skater", "goalie", "team"), "csv")), Map.entry("report", new Param("report", "query", true, "string", List.of(), "csv")), Map.entry("report_type", new Param("report_type", "query", false, "string", List.of("season", "game"), "csv")), Map.entry("aggregate", new Param("aggregate", "query", false, "boolean", List.of(), "csv")), Map.entry("season_from", new Param("season_from", "query", true, "string", List.of(), "csv")), Map.entry("season_to", new Param("season_to", "query", false, "string", List.of(), "csv")), Map.entry("game_type", new Param("game_type", "query", false, "string", List.of("2", "3"), "csv")), Map.entry("position", new Param("position", "query", false, "string", List.of("C", "L", "R", "D", "F"), "csv")), Map.entry("nationality", new Param("nationality", "query", false, "string", List.of(), "csv")), Map.entry("shoots_catches", new Param("shoots_catches", "query", false, "string", List.of("L", "R"), "csv")), Map.entry("franchise_id", new Param("franchise_id", "query", false, "string", List.of(), "csv")), Map.entry("team_id", new Param("team_id", "query", false, "string", List.of(), "csv")), Map.entry("player_id", new Param("player_id", "query", false, "string", List.of(), "csv")), Map.entry("rookie", new Param("rookie", "query", false, "boolean", List.of(), "csv")), Map.entry("active", new Param("active", "query", false, "boolean", List.of(), "csv")), Map.entry("home_road", new Param("home_road", "query", false, "string", List.of("H", "R"), "csv")), Map.entry("opponent_franchise_id", new Param("opponent_franchise_id", "query", false, "string", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("decision", new Param("decision", "query", false, "string", List.of("W", "L", "O"), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi")), Map.entry("sort", new Param("sort", "query", false, "array", List.of(), "multi")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("nhl-stats-config", new Operation("nhl-stats-config", "GET", "/nhl/stats/config", Map.of(), List.of("application/json")));
        operations.put("nhl-teams", new Operation("nhl-teams", "GET", "/nhl/teams", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown NHL operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object clubSchedule(Map<String, ?> params) { return request("nhl-club-schedule", params); }
    public Object clubStats(Map<String, ?> params) { return request("nhl-club-stats", params); }
    public Object clubStatsSeasons(Map<String, ?> params) { return request("nhl-club-stats-seasons", params); }
    public Object countries(Map<String, ?> params) { return request("nhl-countries", params); }
    public Object draftPicks(Map<String, ?> params) { return request("nhl-draft-picks", params); }
    public Object draftRankings(Map<String, ?> params) { return request("nhl-draft-rankings", params); }
    public Object edgeGoalie(Map<String, ?> params) { return request("nhl-edge-goalie", params); }
    public Object edgeSkater(Map<String, ?> params) { return request("nhl-edge-skater", params); }
    public Object edgeTeam(Map<String, ?> params) { return request("nhl-edge-team", params); }
    public Object gamecenterBoxscore(Map<String, ?> params) { return request("nhl-gamecenter-boxscore", params); }
    public Object gamecenterLanding(Map<String, ?> params) { return request("nhl-gamecenter-landing", params); }
    public Object gamecenterPlayByPlay(Map<String, ?> params) { return request("nhl-gamecenter-play-by-play", params); }
    public Object gamecenterRightRail(Map<String, ?> params) { return request("nhl-gamecenter-right-rail", params); }
    public Object gamecenterShifts(Map<String, ?> params) { return request("nhl-gamecenter-shifts", params); }
    public Object gamecenterStory(Map<String, ?> params) { return request("nhl-gamecenter-story", params); }
    public Object leadersGoalies(Map<String, ?> params) { return request("nhl-leaders-goalies", params); }
    public Object leadersSkaters(Map<String, ?> params) { return request("nhl-leaders-skaters", params); }
    public Object player(Map<String, ?> params) { return request("nhl-player", params); }
    public Object playerGameLog(Map<String, ?> params) { return request("nhl-player-game-log", params); }
    public Object playersSearch(Map<String, ?> params) { return request("nhl-players-search", params); }
    public Object playoffBracket(Map<String, ?> params) { return request("nhl-playoff-bracket", params); }
    public Object prospects(Map<String, ?> params) { return request("nhl-prospects", params); }
    public Object roster(Map<String, ?> params) { return request("nhl-roster", params); }
    public Object rosterSeasons(Map<String, ?> params) { return request("nhl-roster-seasons", params); }
    public Object schedule(Map<String, ?> params) { return request("nhl-schedule", params); }
    public Object scores(Map<String, ?> params) { return request("nhl-scores", params); }
    public Object seasons(Map<String, ?> params) { return request("nhl-seasons", params); }
    public Object standings(Map<String, ?> params) { return request("nhl-standings", params); }
    public Object standingsSeasons(Map<String, ?> params) { return request("nhl-standings-seasons", params); }
    public Object stats(Map<String, ?> params) { return request("nhl-stats", params); }
    public Object statsConfig(Map<String, ?> params) { return request("nhl-stats-config", params); }
    public Object teams(Map<String, ?> params) { return request("nhl-teams", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
