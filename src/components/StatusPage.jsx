import React, { useEffect, useState } from "react";
import { GROUPS, groupVenues } from "../lib/status.js";

// Venue health: what the nightly scrape found, in plain language.
// Reached from the footer ("Venue health") or #tab=status. Reads
// public/data/status.json, written by scrapers/monitor.py every run.

const BASE = import.meta.env.BASE_URL || "/";



function when(iso) {
  if (!iso) return "unknown";
  const d = new Date(iso);
  return d.toLocaleString("en-US", {
    timeZone: "America/Los_Angeles", weekday: "short", month: "short",
    day: "numeric", hour: "numeric", minute: "2-digit",
  });
}

export default function StatusPage({ venuesById, onShowDetail }) {
  const [status, setStatus] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${BASE}data/status.json`, { cache: "no-cache" })
      .then((r) => { if (!r.ok) throw new Error(`status.json: ${r.status}`); return r.json(); })
      .then(setStatus)
      .catch((e) => setError(String(e)));
  }, []);

  if (error) return <div className="panel p-6 text-sm">Could not load the health report. {error}</div>;
  if (!status) return <div className="panel p-6 text-sm text-ink/65">Loading the health report…</div>;

  const groups = groupVenues(status.venues);
  const t = status.totals || {};
  const name = (id) => venuesById[id]?.name || id;
  const ageHours = status.generated_at ? (Date.now() - new Date(status.generated_at)) / 36e5 : null;

  return (
    <div className="space-y-4">
      <div className="panel space-y-2 p-4">
        <h2 className="font-display text-lg font-bold">Venue health</h2>
        <p className="text-sm text-ink/70">
          A bot reads every venue's website each night. This page shows what it found on its
          last run, <strong>{when(status.generated_at)}</strong>
          {ageHours != null && ageHours > 36 && (
            <span className="font-semibold text-red-700"> — more than a day and a half ago, so the nightly update may have stopped</span>
          )}.
        </p>
        <p className="text-sm text-ink/70">
          {t.events} events and {t.exhibitions} exhibitions from {t.venues_producing} of {t.venues_checked} venues.
          {status.published === false && (
            <span className="font-semibold text-red-700"> The last run looked wrong, so the site kept the previous day's listings.</span>
          )}
        </p>
        <p className="flex flex-wrap gap-x-4 gap-y-1 text-xs text-ink/65">
          {GROUPS.map((g) => (
            <a key={g.key} href={`#status-${g.key}`} className="underline underline-offset-2 hover:text-ink">
              {g.title}: {groups[g.key].length}
            </a>
          ))}
        </p>
      </div>

      {GROUPS.map((g) => {
        const rows = groups[g.key];
        if (!rows.length) return null;
        const body = (
          <ul className="divide-y divide-black/5">
            {rows.map((v) => (
              <li key={v.venue_id} className="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-0.5 py-2 text-sm">
                <button type="button" onClick={() => onShowDetail?.(v.venue_id)}
                  className="text-left font-medium underline-offset-2 hover:underline">
                  {name(v.venue_id)}
                </button>
                <span className="text-xs tabular-nums text-ink/65">
                  {v.events} events · {v.exhibitions} exhibitions
                </span>
                {g.key !== "ok" && v.reasons?.length > 0 && (
                  <span className="w-full text-xs text-ink/65">{v.reasons.join("; ")}</span>
                )}
                {g.key === "nodates" && typeof v.no_dated_listings === "string" && (
                  <span className="w-full text-xs text-ink/65">{v.no_dated_listings}</span>
                )}
              </li>
            ))}
          </ul>
        );
        return (
          <section key={g.key} id={`status-${g.key}`} className={`rounded-xl border p-4 ${g.tone}`}>
            <h3 className="font-display font-bold">{g.title} ({rows.length})</h3>
            {g.blurb && <p className="mb-2 text-xs text-ink/65">{g.blurb}</p>}
            {g.key === "ok"
              ? <details><summary className="cursor-pointer text-sm text-ink/70">Show all {rows.length}</summary>{body}</details>
              : body}
          </section>
        );
      })}
    </div>
  );
}
