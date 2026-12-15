// Frontend logic checks. Run with: npm test
import test from "node:test";
import assert from "node:assert/strict";
import { resolveDatePreset, matchesDiscipline, filterEvents } from "../../src/lib/filters.js";
import { groupVenues } from "../../src/lib/status.js";

const at = (s) => new Date(s); // local wall-clock
const ymd = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;

test("weekend on a Wednesday is the coming Friday to Sunday", () => {
  const { start, end } = resolveDatePreset("weekend", at("2026-12-09T10:00:00"));
  assert.equal(ymd(start), "2026-12-11");
  assert.equal(ymd(end), "2026-12-13");
});

test("weekend on a Saturday starts now and ends Sunday night", () => {
  const now = at("2026-12-12T15:00:00");
  const { start, end } = resolveDatePreset("weekend", now);
  assert.equal(start.getTime(), now.getTime());
  assert.equal(ymd(end), "2026-12-13");
});

test("weekend on a Sunday is still the current weekend", () => {
  const now = at("2026-12-13T09:00:00");
  const { start, end } = resolveDatePreset("weekend", now);
  assert.equal(start.getTime(), now.getTime());
  assert.equal(ymd(end), "2026-12-13");
});

const art = { id: "hammer", discipline: "visual", type: "museum", region: "westside" };
const stage = { id: "luckman", discipline: "performing", type: "academic", region: "eastside" };

test("a concert at an art venue stays under Art only", () => {
  assert.equal(matchesDiscipline(art, "performing"), false);
  assert.equal(matchesDiscipline(art, "visual"), true);
});

test("a gallery show at a performing venue stays under Performing arts only", () => {
  assert.equal(matchesDiscipline(stage, "visual"), false);
  assert.equal(matchesDiscipline(stage, "performing"), true);
});

test("All shows everything", () => {
  assert.equal(matchesDiscipline(stage, "all"), true);
  assert.equal(matchesDiscipline(art, "all"), true);
});

test("filterEvents keeps Art and Performing arts separate", () => {
  const venuesById = { hammer: art, luckman: stage };
  const far = "2099-01-01T19:00:00-08:00";
  const events = [
    { id: "a", venue_id: "hammer", event_type: "performance", start: far },
    { id: "b", venue_id: "hammer", event_type: "lecture", start: far },
    { id: "c", venue_id: "luckman", event_type: "performance", start: far },
    { id: "d", venue_id: "luckman", event_type: "exhibition", start: far },
  ];
  const ids = (d) => filterEvents(events, venuesById, { discipline: d, datePreset: "all" }).map((e) => e.id).sort();
  assert.deepEqual(ids("performing"), ["c", "d"]);
  assert.deepEqual(ids("visual"), ["a", "b"]);
  assert.deepEqual(ids("all"), ["a", "b", "c", "d"]);
});

test("venue health groups put each venue in exactly one place", () => {
  const g = groupVenues([
    { venue_id: "a", verdict: "red" },
    { venue_id: "b", verdict: "yellow", uncovered: true },
    { venue_id: "c", verdict: "yellow", unreachable: true },
    { venue_id: "d", verdict: "yellow" },
    { venue_id: "e", verdict: "green" },
    { venue_id: "f", verdict: "green", unreachable: true, events: 5 },
    { venue_id: "g", verdict: "yellow", no_dated_listings: "Open by appointment only." },
  ]);
  assert.deepEqual(Object.fromEntries(Object.entries(g).map(([k, v]) => [k, v.map((x) => x.venue_id)])),
    { broken: ["a"], uncovered: ["b"], unreachable: ["c"], nodates: ["g"], warn: ["d"], ok: ["e", "f"] });
});
