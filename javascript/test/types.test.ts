import { NHLClient } from "../src/index.js";

const client = new NHLClient({ apiKey: "test-key" });
void client.clubSchedule({"team": "sample"});
void client.request("nhl-club-schedule", {"team": "sample"});
const streamResponse: Promise<Response> = client.request("nhl-club-schedule", {"team": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("nhl-club-schedule", {"team": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.clubSchedule({"team": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("nhl-club-schedule", {"team": "sample", "season": "sample", "month": "sample", "week": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("nhl-club-schedule", {"team": "sample"}, { responseType: "text" });
void rawText;


void client.countries();
void client.request("nhl-countries");
// @ts-expect-error The selected operation requires its documented params.
void client.clubSchedule();
