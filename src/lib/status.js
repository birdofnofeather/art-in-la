// Venue-health grouping for the Venue health page (src/components/StatusPage.jsx).
// Pure so it can be tested with `npm test`.

export const GROUPS = [
  {
    key: "broken",
    title: "Stopped working",
    blurb: "These venues used to show listings and stopped. They need a fix on our side.",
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
    test: (v) => v.unreachable,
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
