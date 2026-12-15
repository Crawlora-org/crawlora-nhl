import { NHLClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new NHLClient({ apiKey });

  const clubSchedule = await client.clubSchedule({ team: "TOR", season: "20252026" });
  console.log("clubSchedule", clubSchedule);
  const player = await client.player({ player_id: "8478402" });
  console.log("player", player);
