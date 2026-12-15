// Venue-health grouping for the Venue health page (src/components/StatusPage.jsx).
// Pure so it can be tested with `npm test`.

export const GROUPS = [
  {
    key: "broken",
    title: "Needs a fix",
    blurb: "Something on our side needs fixing: the reader stopped finding listings, or the venue moved its calendar page.",
    tone: "border-red-300 bg-red-50",
    test: (v) => v.verdict === "red",
  },
  {
    key: "uncovered",
    title: "Listed, but never read",
    blurb: "We list these venues, but no reader works for their website yet, so the site shows nothing for them.",
    tone: "border-amber-300 bg-amber-50",
    test: (v) => v.uncovered,
  },
  {
    key: "unreachable",
    title: "Their website was down or blocked us",
    blurb: "Usually temporary, and not a fault in our reader.",
    tone: "border-black/10 bg-white",
    // Only when it shows nothing: a venue still listing things is not "down".
    test: (v) => v.unreachable && !v.events && !v.exhibitions,
  },
  {
    key: "nodates",
    title: "Open, but no dates to read",
    blurb: "These venues are open, but their websites list no dated events or exhibitions. We still check them every night, so new dates show up as soon as they post them.",
    tone: "border-black/10 bg-white",
    test: (v) => v.no_dated_listings,
  },
  {
    key: "warn",
    title: "Working, with a warning",
    blurb: "Listings are showing, but something looks lower or different than usual.",
    tone: "border-black/10 bg-white",
    test: (v) => v.verdict === "yellow",
  },
  {
    key: "ok",
    title: "Working",
    blurb: "",
    tone: "border-black/10 bg-white",
    test: () => true,
  },
];

export function groupVenues(venues) {
  const out = Object.fromEntries(GROUPS.map((g) => [g.key, []]));
  for (const v of venues || []) {
    const g = GROUPS.find((gr) => gr.test(v));
    out[g.key].push(v);
  }
  return out;
}
