import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class NHLClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-nhl-js/0.1.0" });
    this["clubSchedule"] = (...args) => this.request("nhl-club-schedule", ...args);
    this["clubStats"] = (...args) => this.request("nhl-club-stats", ...args);
    this["clubStatsSeasons"] = (...args) => this.request("nhl-club-stats-seasons", ...args);
    this["countries"] = (...args) => this.request("nhl-countries", ...args);
    this["draftPicks"] = (...args) => this.request("nhl-draft-picks", ...args);
    this["draftRankings"] = (...args) => this.request("nhl-draft-rankings", ...args);
    this["edgeGoalie"] = (...args) => this.request("nhl-edge-goalie", ...args);
    this["edgeSkater"] = (...args) => this.request("nhl-edge-skater", ...args);
    this["edgeTeam"] = (...args) => this.request("nhl-edge-team", ...args);
    this["gamecenterBoxscore"] = (...args) => this.request("nhl-gamecenter-boxscore", ...args);
    this["gamecenterLanding"] = (...args) => this.request("nhl-gamecenter-landing", ...args);
    this["gamecenterPlayByPlay"] = (...args) => this.request("nhl-gamecenter-play-by-play", ...args);
    this["gamecenterRightRail"] = (...args) => this.request("nhl-gamecenter-right-rail", ...args);
    this["gamecenterShifts"] = (...args) => this.request("nhl-gamecenter-shifts", ...args);
    this["gamecenterStory"] = (...args) => this.request("nhl-gamecenter-story", ...args);
    this["leadersGoalies"] = (...args) => this.request("nhl-leaders-goalies", ...args);
    this["leadersSkaters"] = (...args) => this.request("nhl-leaders-skaters", ...args);
    this["player"] = (...args) => this.request("nhl-player", ...args);
    this["playerGameLog"] = (...args) => this.request("nhl-player-game-log", ...args);
    this["playersSearch"] = (...args) => this.request("nhl-players-search", ...args);
    this["playoffBracket"] = (...args) => this.request("nhl-playoff-bracket", ...args);
    this["prospects"] = (...args) => this.request("nhl-prospects", ...args);
    this["roster"] = (...args) => this.request("nhl-roster", ...args);
    this["rosterSeasons"] = (...args) => this.request("nhl-roster-seasons", ...args);
    this["schedule"] = (...args) => this.request("nhl-schedule", ...args);
    this["scores"] = (...args) => this.request("nhl-scores", ...args);
    this["seasons"] = (...args) => this.request("nhl-seasons", ...args);
    this["standings"] = (...args) => this.request("nhl-standings", ...args);
    this["standingsSeasons"] = (...args) => this.request("nhl-standings-seasons", ...args);
    this["stats"] = (...args) => this.request("nhl-stats", ...args);
    this["statsConfig"] = (...args) => this.request("nhl-stats-config", ...args);
    this["teams"] = (...args) => this.request("nhl-teams", ...args);
  }
}

export { NHLClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default NHLClient;
