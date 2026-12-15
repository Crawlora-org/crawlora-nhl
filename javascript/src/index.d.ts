import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class NHLClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clubSchedule(params: OperationParamsMap["nhl-club-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clubStats(params: OperationParamsMap["nhl-club-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clubStatsSeasons(params: OperationParamsMap["nhl-club-stats-seasons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  countries(params?: OperationParamsMap["nhl-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  draftPicks(params?: OperationParamsMap["nhl-draft-picks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  draftRankings(params?: OperationParamsMap["nhl-draft-rankings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  edgeGoalie(params: OperationParamsMap["nhl-edge-goalie"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  edgeSkater(params: OperationParamsMap["nhl-edge-skater"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  edgeTeam(params: OperationParamsMap["nhl-edge-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterBoxscore(params: OperationParamsMap["nhl-gamecenter-boxscore"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterLanding(params: OperationParamsMap["nhl-gamecenter-landing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterPlayByPlay(params: OperationParamsMap["nhl-gamecenter-play-by-play"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterRightRail(params: OperationParamsMap["nhl-gamecenter-right-rail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterShifts(params: OperationParamsMap["nhl-gamecenter-shifts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamecenterStory(params: OperationParamsMap["nhl-gamecenter-story"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leadersGoalies(params?: OperationParamsMap["nhl-leaders-goalies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leadersSkaters(params?: OperationParamsMap["nhl-leaders-skaters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["nhl-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerGameLog(params: OperationParamsMap["nhl-player-game-log"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playersSearch(params: OperationParamsMap["nhl-players-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playoffBracket(params: OperationParamsMap["nhl-playoff-bracket"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  prospects(params: OperationParamsMap["nhl-prospects"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  roster(params: OperationParamsMap["nhl-roster"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rosterSeasons(params: OperationParamsMap["nhl-roster-seasons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params?: OperationParamsMap["nhl-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scores(params?: OperationParamsMap["nhl-scores"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasons(params?: OperationParamsMap["nhl-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standings(params?: OperationParamsMap["nhl-standings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standingsSeasons(params?: OperationParamsMap["nhl-standings-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stats(params: OperationParamsMap["nhl-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statsConfig(params?: OperationParamsMap["nhl-stats-config"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params?: OperationParamsMap["nhl-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clubSchedule(params: OperationParamsMap["nhl-club-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clubStats(params: OperationParamsMap["nhl-club-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clubStatsSeasons(params: OperationParamsMap["nhl-club-stats-seasons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  countries(params?: OperationParamsMap["nhl-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  draftPicks(params?: OperationParamsMap["nhl-draft-picks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  draftRankings(params?: OperationParamsMap["nhl-draft-rankings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  edgeGoalie(params: OperationParamsMap["nhl-edge-goalie"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  edgeSkater(params: OperationParamsMap["nhl-edge-skater"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  edgeTeam(params: OperationParamsMap["nhl-edge-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterBoxscore(params: OperationParamsMap["nhl-gamecenter-boxscore"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterLanding(params: OperationParamsMap["nhl-gamecenter-landing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterPlayByPlay(params: OperationParamsMap["nhl-gamecenter-play-by-play"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterRightRail(params: OperationParamsMap["nhl-gamecenter-right-rail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterShifts(params: OperationParamsMap["nhl-gamecenter-shifts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamecenterStory(params: OperationParamsMap["nhl-gamecenter-story"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leadersGoalies(params?: OperationParamsMap["nhl-leaders-goalies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leadersSkaters(params?: OperationParamsMap["nhl-leaders-skaters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["nhl-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerGameLog(params: OperationParamsMap["nhl-player-game-log"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playersSearch(params: OperationParamsMap["nhl-players-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playoffBracket(params: OperationParamsMap["nhl-playoff-bracket"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  prospects(params: OperationParamsMap["nhl-prospects"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  roster(params: OperationParamsMap["nhl-roster"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rosterSeasons(params: OperationParamsMap["nhl-roster-seasons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params?: OperationParamsMap["nhl-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scores(params?: OperationParamsMap["nhl-scores"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasons(params?: OperationParamsMap["nhl-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standings(params?: OperationParamsMap["nhl-standings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standingsSeasons(params?: OperationParamsMap["nhl-standings-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stats(params: OperationParamsMap["nhl-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statsConfig(params?: OperationParamsMap["nhl-stats-config"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params?: OperationParamsMap["nhl-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  clubSchedule(...args: OperationRequestArgs<"nhl-club-schedule">): Promise<OperationResponseMap["nhl-club-schedule"]>;
  clubStats(...args: OperationRequestArgs<"nhl-club-stats">): Promise<OperationResponseMap["nhl-club-stats"]>;
  clubStatsSeasons(...args: OperationRequestArgs<"nhl-club-stats-seasons">): Promise<OperationResponseMap["nhl-club-stats-seasons"]>;
  countries(...args: OperationRequestArgs<"nhl-countries">): Promise<OperationResponseMap["nhl-countries"]>;
  draftPicks(...args: OperationRequestArgs<"nhl-draft-picks">): Promise<OperationResponseMap["nhl-draft-picks"]>;
  draftRankings(...args: OperationRequestArgs<"nhl-draft-rankings">): Promise<OperationResponseMap["nhl-draft-rankings"]>;
  edgeGoalie(...args: OperationRequestArgs<"nhl-edge-goalie">): Promise<OperationResponseMap["nhl-edge-goalie"]>;
  edgeSkater(...args: OperationRequestArgs<"nhl-edge-skater">): Promise<OperationResponseMap["nhl-edge-skater"]>;
  edgeTeam(...args: OperationRequestArgs<"nhl-edge-team">): Promise<OperationResponseMap["nhl-edge-team"]>;
  gamecenterBoxscore(...args: OperationRequestArgs<"nhl-gamecenter-boxscore">): Promise<OperationResponseMap["nhl-gamecenter-boxscore"]>;
  gamecenterLanding(...args: OperationRequestArgs<"nhl-gamecenter-landing">): Promise<OperationResponseMap["nhl-gamecenter-landing"]>;
  gamecenterPlayByPlay(...args: OperationRequestArgs<"nhl-gamecenter-play-by-play">): Promise<OperationResponseMap["nhl-gamecenter-play-by-play"]>;
  gamecenterRightRail(...args: OperationRequestArgs<"nhl-gamecenter-right-rail">): Promise<OperationResponseMap["nhl-gamecenter-right-rail"]>;
  gamecenterShifts(...args: OperationRequestArgs<"nhl-gamecenter-shifts">): Promise<OperationResponseMap["nhl-gamecenter-shifts"]>;
  gamecenterStory(...args: OperationRequestArgs<"nhl-gamecenter-story">): Promise<OperationResponseMap["nhl-gamecenter-story"]>;
  leadersGoalies(...args: OperationRequestArgs<"nhl-leaders-goalies">): Promise<OperationResponseMap["nhl-leaders-goalies"]>;
  leadersSkaters(...args: OperationRequestArgs<"nhl-leaders-skaters">): Promise<OperationResponseMap["nhl-leaders-skaters"]>;
  player(...args: OperationRequestArgs<"nhl-player">): Promise<OperationResponseMap["nhl-player"]>;
  playerGameLog(...args: OperationRequestArgs<"nhl-player-game-log">): Promise<OperationResponseMap["nhl-player-game-log"]>;
  playersSearch(...args: OperationRequestArgs<"nhl-players-search">): Promise<OperationResponseMap["nhl-players-search"]>;
  playoffBracket(...args: OperationRequestArgs<"nhl-playoff-bracket">): Promise<OperationResponseMap["nhl-playoff-bracket"]>;
  prospects(...args: OperationRequestArgs<"nhl-prospects">): Promise<OperationResponseMap["nhl-prospects"]>;
  roster(...args: OperationRequestArgs<"nhl-roster">): Promise<OperationResponseMap["nhl-roster"]>;
  rosterSeasons(...args: OperationRequestArgs<"nhl-roster-seasons">): Promise<OperationResponseMap["nhl-roster-seasons"]>;
  schedule(...args: OperationRequestArgs<"nhl-schedule">): Promise<OperationResponseMap["nhl-schedule"]>;
  scores(...args: OperationRequestArgs<"nhl-scores">): Promise<OperationResponseMap["nhl-scores"]>;
  seasons(...args: OperationRequestArgs<"nhl-seasons">): Promise<OperationResponseMap["nhl-seasons"]>;
  standings(...args: OperationRequestArgs<"nhl-standings">): Promise<OperationResponseMap["nhl-standings"]>;
  standingsSeasons(...args: OperationRequestArgs<"nhl-standings-seasons">): Promise<OperationResponseMap["nhl-standings-seasons"]>;
  stats(...args: OperationRequestArgs<"nhl-stats">): Promise<OperationResponseMap["nhl-stats"]>;
  statsConfig(...args: OperationRequestArgs<"nhl-stats-config">): Promise<OperationResponseMap["nhl-stats-config"]>;
  teams(...args: OperationRequestArgs<"nhl-teams">): Promise<OperationResponseMap["nhl-teams"]>;
}
export { NHLClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default NHLClient;
