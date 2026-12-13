import React, {
  lazy, Suspense, useCallback, useEffect, useMemo, useRef, useState,
} from "react";
import Header from "./components/Header.jsx";
import FilterBar from "./components/FilterBar.jsx";
import EventList from "./components/EventList.jsx";
import ExhibitionsByVenue from "./components/ExhibitionsByVenue.jsx";
import VenueList from "./components/VenueList.jsx";
import VenueDetail from "./components/VenueDetail.jsx";
import AboutDialog from "./components/AboutDialog.jsx";
import StatusPage from "./components/StatusPage.jsx";
import { loadAll } from "./lib/data.js";
import { useFavorites } from "./lib/useFavorites.js";
import {
  indexVenues, filterVenues, filterEvents, sortEvents,
  eventfulVenueIds, isUpcoming, partitionByMode, liveExhibitionsOnView,
  sortByEndingSoonest, searchEvents, searchVenues, matchesDiscipline, eventMatchesDiscipline,
} from "./lib/filters.js";

// Art / Performing arts / All — remembered per visitor (a convenience only;
// the page works identically when storage is unavailable).
const DISC_KEY = "artinla.discipline";
function storedDiscipline() {
  try {
    const v = window.localStorage.getItem(DISC_KEY);
    return DISCIPLINES.some((d) => d.key === v) ? v : null;
  } catch { return null; }
}
import { ARCHIVE_LAUNCH_DATE, DEFAULT_DISCIPLINE, DISCIPLINES } from "./lib/constants.js";

// Lazy-load the Leaflet map — keeps it out of the initial bundle (~150 kb).
const VenueMap = lazy(() => import("./components/VenueMap.jsx"));

// ── URL hash helpers ──────────────────────────────────────────────────────────
function readHash() {
  try { return new URLSearchParams(window.location.hash.slice(1)); }
  catch { return new URLSearchParams(); }
}
function writeHash(params) {
  const str = params.toString();
  window.history.replaceState(null, "", str ? "#" + str : window.location.pathname);
}

// ── Skeleton card ─────────────────────────────────────────────────────────────
function SkeletonCard() {
  return (
    <div className="panel overflow-hidden animate-pulse">
      <div className="h-1 w-full bg-ink/10" />
      <div className="space-y-3 p-4">
        <div className="flex gap-2">
          <div className="h-5 w-16 rounded-full bg-ink/10" />
          <div className="h-5 w-20 rounded-full bg-ink/10" />
        </div>
        <div className="h-6 w-3/4 rounded bg-ink/10" />
        <div className="h-4 w-1/2 rounded bg-ink/10" />
        <div className="h-4 w-1/3 rounded bg-ink/10" />
      </div>
    </div>
  );
}
function SkeletonGrid({ count = 6 }) {
  return (
    <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
      {Array.from({ length: count }, (_, i) => <SkeletonCard key={i} />)}
    </div>
  );
}

// A single shared filter set applies across What's On / Events / Exhibitions /
// Map / Venues — a filter set on one tab follows you to the next (tabs simply
// ignore the parts that don't apply). Archive is the one exception: it reads
// only the free-text query. Sets are never mutated in place — toggles always
// create a fresh Set — so this frozen empty stays a safe shared identity.
const EMPTY_FILTERS = Object.freeze({
  types: new Set(), regions: new Set(), eventTypes: new Set(),
  datePreset: "all", customStart: "", customEnd: "", query: "",
  free: false, family: false,
});

// Landing default for the "When" filter: this weekend (Friday to Sunday;
// from Monday to Thursday, the coming weekend). Owner decision 2026-12-13.
function defaultDatePreset() {
  return "weekend";
}

// ─────────────────────────────────────────────────────────────────────────────
export default function App() {
  const [loading, setLoading]   = useState(true);
  const [error, setError]       = useState(null);
  const [data, setData]         = useState({ venues: [], events: [], archive: [], scrapedVenues: [] });

  // Favorites (persisted to localStorage)
  const { favs, toggle: toggleFav } = useFavorites();

  // Navigation — What's On is the landing tab.
  const [tab,  setTab]  = useState("events");

  // Shared filter state (single set across all tabs; Archive uses only `query`).
  const [filters, setFilters] = useState(() => ({
    ...EMPTY_FILTERS, datePreset: defaultDatePreset(),
  }));
  const { types, regions, eventTypes, datePreset, customStart, customEnd, query, free, family } = filters;
  const [discipline, setDisciplineState] = useState(() => storedDiscipline() || DEFAULT_DISCIPLINE);
  const setDiscipline = useCallback((d) => {
    setDisciplineState(d);
    try { window.localStorage.setItem(DISC_KEY, d); } catch { /* storage unavailable */ }
  }, []);
  const patchFilters = useCallback((p) => {
    setFilters((prev) => ({ ...prev, ...p }));
  }, []);
  const setTypes       = (v) => patchFilters({ types: v });
  const setRegions     = (v) => patchFilters({ regions: v });
  const setEventTypes  = (v) => patchFilters({ eventTypes: v });
  const setDatePreset  = (v) => patchFilters({ datePreset: v });
  const setCustomStart = (v) => patchFilters({ customStart: v });
  const setCustomEnd   = (v) => patchFilters({ customEnd: v });
  const setQuery       = (v) => patchFilters({ query: v });
  const setFree        = (v) => patchFilters({ free: v });
  const setFamily      = (v) => patchFilters({ family: v });

  // Map filter toggle
  const [mapOnlyEventful, setMapOnlyEventful] = useState(true);

  // Cross-linking: which venue is "focused" on the map
  const [focusedVenueId, setFocusedVenueId] = useState(null);

  // Venue detail panel
  const [detailVenueId, setDetailVenueId] = useState(null);

  // Archive sub-view: past events vs past exhibitions
  const [archiveMode, setArchiveMode] = useState("events");

  // Events tab: collapse each venue's events into one stacked card (e.g. Academy
  // Museum's near-daily screenings). null = the default, which is stacked
  // (owner decision 2026-12-13); an explicit choice is kept until reset.
  const [stackByVenue, setStackByVenue] = useState(null);
  const [isMobile, setIsMobile] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia("(max-width: 640px)");
    const apply = () => setIsMobile(mq.matches);
    apply();
    mq.addEventListener?.("change", apply);
    return () => mq.removeEventListener?.("change", apply);
  }, []);

  // Shared link (#event=<id>): which item to jump to, and a notice when the
  // shared item has already ended or no longer exists.
  const [sharedId, setSharedId] = useState(null);
  const [sharedNotice, setSharedNotice] = useState(null);

  // About / feedback dialog
  const [aboutOpen, setAboutOpen] = useState(false);

  // ── URL hash: read on mount ────────────────────────────────────────────────
  const hashInit = useRef(false);
  useEffect(() => {
    if (hashInit.current) return;
    hashInit.current = true;
    applyHash(readHash());
    // A link to this page with a different #… (for example the "Venue health"
    // link in an alert, opened while the site is already open in that tab)
    // changes only the hash. Our own updates use replaceState, which does not
    // fire this event, so this only reacts to the reader's own navigation.
    const onHashChange = () => applyHash(readHash());
    window.addEventListener("hashchange", onHashChange);
    return () => window.removeEventListener("hashchange", onHashChange);
  }, []);

  function applyHash(p) {
    const initTab = p.get("mode") === "exhibitions" ? "exhibitions" : (p.get("tab") || "events");
    // Hydrate the shared filter set from the URL (falling back to the landing
    // default for the date preset when the URL doesn't pin one).
    const slice = { ...EMPTY_FILTERS, datePreset: defaultDatePreset() };
    if (p.get("types"))   slice.types = new Set(p.get("types").split(","));
    if (p.get("regions")) slice.regions = new Set(p.get("regions").split(","));
    if (p.get("etypes"))  slice.eventTypes = new Set(p.get("etypes").split(","));
    if (p.get("date"))    slice.datePreset = p.get("date");
    if (p.get("from"))    slice.customStart = p.get("from");
    if (p.get("to"))      slice.customEnd = p.get("to");
    if (p.get("q"))       slice.query = p.get("q");
    if (p.get("free"))    slice.free = p.get("free") === "1";
    if (p.get("family"))  slice.family = p.get("family") === "1";
    setDisciplineState(DISCIPLINES.some((d) => d.key === p.get("d")) ? p.get("d") : (storedDiscipline() || DEFAULT_DISCIPLINE));
    setFilters(slice);
    setTab(initTab);
    setMapOnlyEventful(p.get("map") !== "all");
    setDetailVenueId(p.get("venue") || null);
    if (p.get("event")) setSharedId(p.get("event"));
  }

  // ── URL hash: write the ACTIVE tab's filters ──────────────────────────────
  useEffect(() => {
    if (!hashInit.current) return;
    const p = new URLSearchParams();
    p.set("tab", tab);
    if (discipline !== DEFAULT_DISCIPLINE) p.set("d", discipline);
    if (types.size)   p.set("types",   [...types].join(","));
    if (regions.size) p.set("regions", [...regions].join(","));
    if (eventTypes.size) p.set("etypes", [...eventTypes].join(","));
    if (datePreset && datePreset !== "all") p.set("date", datePreset);
    if (customStart) p.set("from", customStart);
    if (customEnd)   p.set("to",   customEnd);
    if (free)   p.set("free", "1");
    if (family) p.set("family", "1");
    if (!mapOnlyEventful) p.set("map", "all");
    if (query.trim()) p.set("q", query.trim());
    if (detailVenueId) p.set("venue", detailVenueId);
    writeHash(p);
  }, [tab, discipline, types, regions, eventTypes, datePreset, customStart, customEnd, free, family, mapOnlyEventful, query, detailVenueId]);

  // Venue-type filters that don't exist in the new Art/Performing view would
  // silently empty the results with no visible chip — drop them on switch.
  useEffect(() => {
    if (!data.venues.length || types.size === 0) return;
    const ok = new Set(data.venues.filter((v) => matchesDiscipline(v, discipline)).map((v) => v.type));
    const kept = [...types].filter((t) => ok.has(t));
    if (kept.length !== types.size) setFilters((prev) => ({ ...prev, types: new Set(kept) }));
  }, [discipline, data.venues]); // eslint-disable-line react-hooks/exhaustive-deps

  // Performing-arts venues have no exhibitions: leave that tab when switching.
  useEffect(() => {
    if (discipline === "performing" && tab === "exhibitions") setTab("events");
  }, [discipline, tab]);

  // ── Data load (extracted for retry) ───────────────────────────────────────
  const load = useCallback(() => {
    setLoading(true);
    setError(null);
    loadAll()
      .then((d) => { setData(d); setLoading(false); })
      .catch((e) => { setError(String(e)); setLoading(false); });
  }, []);
  useEffect(() => { load(); }, [load]);

  // ── Derived data ──────────────────────────────────────────────────────────
  const venuesById  = useMemo(() => indexVenues(data.venues),   [data.venues]);
  const scrapedIds  = useMemo(() => new Set(data.scrapedVenues || []), [data.scrapedVenues]);

  const { oneoff: allOneoff, exhibitions: allExhibitions } = useMemo(
    () => partitionByMode(data.events), [data.events]
  );
  const upcomingEvents  = useMemo(() => allOneoff.filter((ev) => isUpcoming(ev)),      [allOneoff]);
  const liveExhibitions = useMemo(() => allExhibitions.filter((ev) => isUpcoming(ev)), [allExhibitions]);
  const eventfulIds     = useMemo(() => eventfulVenueIds(upcomingEvents),  [upcomingEvents]);

  const filteredVenues = useMemo(
    () => searchVenues(filterVenues(data.venues, { discipline, types, regions }), query),
    [data.venues, discipline, types, regions, query]
  );

  const filteredEvents = useMemo(
    () => sortEvents(searchEvents(filterEvents(upcomingEvents, venuesById, {
      discipline, venueTypes: types, eventTypes, regions,
      datePreset: datePreset !== "custom" ? datePreset : "all",
      startDate: datePreset === "custom" ? customStart : undefined,
      endDate:   datePreset === "custom" ? customEnd   : undefined,
      free, family,
    }), venuesById, query)),
    [upcomingEvents, venuesById, discipline, types, eventTypes, regions, datePreset, customStart, customEnd, free, family, query]
  );

  const filteredExhibitions = useMemo(
    () => sortByEndingSoonest(searchEvents(filterEvents(
      liveExhibitionsOnView(liveExhibitions),
      venuesById, { discipline, venueTypes: types, regions, free, family }
    ), venuesById, query)),
    [liveExhibitions, venuesById, discipline, types, regions, free, family, query]
  );

  // Map: with "venues with events" on, show exactly the venues that have
  // something matching the current filters (dates, Free, Family, search…),
  // so the map and the lists always agree.
  const mapEventfulIds = useMemo(() => {
    const ids = new Set(filteredEvents.map((e) => e.venue_id));
    for (const e of filteredExhibitions) ids.add(e.venue_id);
    return ids;
  }, [filteredEvents, filteredExhibitions]);
  const mapVenues = useMemo(() => {
    const hasEventFilter = query.trim() || free || family || eventTypes.size;
    const base = searchVenues(filterVenues(data.venues, { discipline, types, regions }), "");
    const shown = (mapOnlyEventful || hasEventFilter) ? base.filter((v) => mapEventfulIds.has(v.id)) : base;
    // "Show on map" must always find its venue, even one with no upcoming
    // events or outside the current filters — otherwise there is nothing to
    // zoom to (this is why it only worked for busy venues like the Getty).
    if (focusedVenueId && !shown.some((v) => v.id === focusedVenueId)) {
      const f = data.venues.find((v) => v.id === focusedVenueId);
      if (f) return [...shown, f];
    }
    return shown;
  }, [data.venues, discipline, types, regions, mapOnlyEventful, mapEventfulIds, query, free, family, eventTypes, focusedVenueId]);

  // Venue types relevant to the current Art / Performing choice.
  const typeOptions = useMemo(() => {
    const present = new Set(data.venues.filter((v) => matchesDiscipline(v, discipline)).map((v) => v.type));
    return ["museum", "community", "alternative", "academic", "theater", "music", "center"].filter((t) => present.has(t));
  }, [data.venues, discipline]);

  // Archive holds both past events and past exhibitions. It is deliberately
  // ISOLATED from the org/region/event-type filters used on other tabs (those
  // shouldn't carry over here) — only the Events/Exhibitions toggle and the
  // free-text search apply.
  const { oneoff: archiveOneoff, exhibitions: archiveExhibitions } = useMemo(
    () => partitionByMode(data.archive), [data.archive]
  );
  const filteredArchive = useMemo(() => {
    const base = archiveMode === "exhibitions" ? archiveExhibitions : archiveOneoff;
    return sortEvents(searchEvents(base, venuesById, query)).reverse();
  }, [archiveMode, archiveOneoff, archiveExhibitions, venuesById, query]);

  // Saved items
  const savedEvents = useMemo(
    () => [...upcomingEvents, ...liveExhibitions].filter((ev) => favs.has(ev.id)),
    [upcomingEvents, liveExhibitions, favs]
  );
  const savedVenues = useMemo(
    () => data.venues.filter((v) => favs.has(v.id)),
    [data.venues, favs]
  );

  // Freshness signal: newest scraped_at across all events.
  const lastUpdated = useMemo(() => {
    let max = null;
    for (const ev of data.events) {
      if (ev.scraped_at && (!max || ev.scraped_at > max)) max = ev.scraped_at;
    }
    return max ? new Date(max) : null;
  }, [data.events]);

  // The About dialog is a modal — navigating underneath it should close it
  // (on mobile it otherwise appears to "stick" across pages).
  useEffect(() => { setAboutOpen(false); }, [tab]);

  // Clear detailVenueId if the venue isn't in the loaded data (defensive).
  useEffect(() => {
    if (detailVenueId && Object.keys(venuesById).length > 0 && !venuesById[detailVenueId]) {
      setDetailVenueId(null);
    }
  }, [detailVenueId, venuesById]);

  // Resolve a shared link once data is loaded: show the item with filters
  // cleared (so nothing hides it), in the right tab and Art/Performing view.
  useEffect(() => {
    if (!sharedId || loading || !data.events.length) return;
    const all = [...upcomingEvents, ...liveExhibitionsOnView(liveExhibitions)];
    const ev = all.find((e) => e.id === sharedId);
    if (!ev) {
      const past = (data.archive || []).find((e) => e.id === sharedId);
      setSharedNotice(past ? `“${past.title}” has already ended. Here's what's on now.` : "That shared listing is no longer shown. Here's what's on now.");
      setSharedId(null);
      return;
    }
    const v = venuesById[ev.venue_id];
    setFilters({ ...EMPTY_FILTERS, datePreset: "all" });
    setDisciplineState(v && v.discipline === "performing" ? "performing" : "visual");
    setStackByVenue(false);
    setTab(ev.event_type === "exhibition" ? "exhibitions" : "events");
    const t = setTimeout(() => {
      const el = document.getElementById(`ev-${ev.id}`);
      if (el) {
        el.scrollIntoView({ block: "center", behavior: "smooth" });
        el.querySelector("a, button")?.focus({ preventScroll: true });
      }
    }, 350);
    const done = setTimeout(() => setSharedId(null), 4000);   // release the highlight
    return () => { clearTimeout(t); clearTimeout(done); };
  }, [sharedId, loading, data, upcomingEvents, liveExhibitions, venuesById]);

  // ── Callbacks ─────────────────────────────────────────────────────────────
  // Reset clears only the current tab's filters.
  const onReset = () => { setFilters({ ...EMPTY_FILTERS, datePreset: defaultDatePreset() }); setStackByVenue(null); };
  const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;

  const onHome = () => {
    setFilters({ ...EMPTY_FILTERS, datePreset: defaultDatePreset() });
    setStackByVenue(null);
    setMapOnlyEventful(true);
    setFocusedVenueId(null);
    setDetailVenueId(null);
    setTab("events");
  };

  const onShowOnMap = (venueId) => {
    setFocusedVenueId(null);
    setTimeout(() => setFocusedVenueId(venueId), 0);
    setTab("map");
  };

  const onGoToEvents = (venueId) => {
    const venue = venuesById[venueId];
    patchFilters({ query: venue?.name || "" });
    setTab("events");
  };

  // Stack-by-venue: stacked unless the visitor turns it off.
  const effectiveStack = stackByVenue ?? true;

  const onViewExhibitions = useMemo(
    () => liveExhibitionsOnView(liveExhibitions), [liveExhibitions]
  );
  const inDisc = (ev) => eventMatchesDiscipline(ev, venuesById[ev.venue_id], discipline);
  const stats = {
    venues:      data.venues.filter((v) => matchesDiscipline(v, discipline)).length,
    events:      upcomingEvents.filter(inDisc).length,
    exhibitions: discipline === "performing" ? null : onViewExhibitions.filter(inDisc).length,
  };
  const resultLabel = loading ? null : ({
    events: plural(filteredEvents.length, "event"),
    exhibitions: `${plural(filteredExhibitions.length, "exhibition")} on view`,
    venues: plural(filteredVenues.length, "venue"),
    map: plural(mapVenues.length, "venue"),
  })[tab] || null;
  const onViewInDisc = onViewExhibitions.filter(inDisc);

  // ── Render ────────────────────────────────────────────────────────────────
  return (
    <div className="min-h-screen">
      <Header tab={tab} setTab={setTab} stats={loading ? null : stats} savedCount={favs.size} onHome={onHome} onAbout={() => setAboutOpen(true)} lastUpdated={lastUpdated} discipline={discipline} setDiscipline={setDiscipline} />

      <main className="mx-auto max-w-7xl space-y-4 px-3 pb-4 pt-3 md:space-y-6 md:p-6">
        {/* Error panel with retry */}
        {error && (
          <div className="panel p-6 text-center space-y-3">
            <p className="text-sm font-medium">We couldn't load the latest event data.</p>
            <p className="text-xs text-ink/65">{error}</p>
            <button type="button" onClick={load} className="chip">
              Try again
            </button>
          </div>
        )}

        {sharedNotice && (
          <div role="status" className="panel flex items-start justify-between gap-3 p-3 text-sm">
            <span>{sharedNotice}</span>
            <button type="button" className="text-ink/65 underline" onClick={() => setSharedNotice(null)}>Dismiss</button>
          </div>
        )}

        {/* FilterBar visible on every listing tab (even while loading) */}
        {tab !== "status" && <FilterBar
          tab={tab}
          query={query} setQuery={setQuery}
          types={types} setTypes={setTypes} typeOptions={typeOptions}
          eventTypes={eventTypes} setEventTypes={setEventTypes}
          regions={regions} setRegions={setRegions}
          datePreset={datePreset} setDatePreset={setDatePreset}
          customStart={customStart} setCustomStart={setCustomStart}
          customEnd={customEnd}     setCustomEnd={setCustomEnd}
          free={free} setFree={setFree}
          family={family} setFamily={setFamily}
          onReset={onReset}
          resultLabel={resultLabel}
          groupByVenue={tab === "events" ? effectiveStack : null}
          setGroupByVenue={(v) => setStackByVenue(v)}
        />}

        {loading ? (
          <SkeletonGrid count={tab === "map" ? 0 : 6} />
        ) : (
          <>
            {tab === "map" && (
              <Suspense fallback={<div className="panel p-6 text-center text-sm text-ink/65">Loading map…</div>}>
                <VenueMap
                  venues={mapVenues}
                  eventfulIds={mapEventfulIds}
                  onlyEventful={mapOnlyEventful}
                  setOnlyEventful={setMapOnlyEventful}
                  upcomingEvents={filteredEvents}
                  focusedVenueId={focusedVenueId}
                  onShowDetail={setDetailVenueId}
                  onGoToEvents={onGoToEvents}
                />
              </Suspense>
            )}

            {tab === "events" && (
              <>
                {discipline !== "performing" && (
                  <p className="hidden text-xs text-ink/65 sm:block">
                    Looking for commercial galleries? Try{" "}
                    <a href="https://artguide.artforum.com/" target="_blank" rel="noreferrer"
                      className="font-medium underline underline-offset-2 hover:text-ink">Artforum artguide</a>.
                  </p>
                )}
                <EventList
                  events={filteredEvents}
                  venuesById={venuesById}
                  onShowOnMap={onShowOnMap}
                  onReset={onReset}
                  favs={favs}
                  onToggleFav={toggleFav}
                  stackByVenue={effectiveStack}
                  highlightId={sharedId}
                  emptyAction={datePreset === "weekend" ? { label: "Show next weekend", onClick: () => setDatePreset("nextweekend") } : null}
                />
                {datePreset === "weekend" && filteredEvents.length > 0 && (
                  <div className="pt-2 text-center">
                    <button
                      type="button"
                      onClick={() => setDatePreset("nextweekend")}
                      className="font-medium text-accent underline underline-offset-2 hover:text-ink"
                    >
                      Next weekend →
                    </button>
                  </div>
                )}
                {discipline !== "performing" && onViewInDisc.length > 0 && (
                  <div className="pt-2 text-center">
                    <button
                      type="button"
                      onClick={() => setTab("exhibitions")}
                      className="font-medium text-accent underline underline-offset-2 hover:text-ink"
                    >
                      Also on view: {plural(onViewInDisc.length, "exhibition")} →
                    </button>
                  </div>
                )}
              </>
            )}

            {tab === "exhibitions" && (
              <>
                <p className="text-xs text-ink/65">Temporary exhibitions on view now, ending soonest first.</p>
                <ExhibitionsByVenue
                  exhibitions={filteredExhibitions}
                  highlightId={sharedId}
                  venuesById={venuesById}
                  onShowDetail={setDetailVenueId}
                  onReset={onReset}
                  favs={favs}
                  onToggleFav={toggleFav}
                />
              </>
            )}

            {tab === "venues" && (
              <>
                <VenueList
                  onReset={onReset}
                  venues={filteredVenues}
                  eventfulIds={eventfulIds}
                  scrapedIds={scrapedIds}
                  onShowOnMap={onShowOnMap}
                  onShowDetail={setDetailVenueId}
                  favs={favs}
                  onToggleFav={toggleFav}
                />
              </>
            )}

            {tab === "status" && (
              <StatusPage venuesById={venuesById} onShowDetail={setDetailVenueId} />
            )}

            {tab === "archive" && (
              <>
                <div className="panel p-3 text-xs text-ink/65">
                  Archive launched {new Date(ARCHIVE_LAUNCH_DATE).toLocaleDateString(
                    "en-US", { year: "numeric", month: "long", day: "numeric" }
                  )}. Past listings captured by the daily scrape appear here.
                </div>

                {/* Events / Exhibitions toggle (archive holds both) */}
                <div className="flex gap-2">
                  {[["events", "Events"], ["exhibitions", "Exhibitions"]].map(([key, label]) => (
                    <button
                      key={key}
                      type="button"
                      onClick={() => setArchiveMode(key)}
                      className={`chip ${archiveMode === key ? "chip-active" : ""}`}
                    >
                      {label}
                    </button>
                  ))}
                </div>

                <div role="status" aria-live="polite" className="text-xs text-ink/65">
                  {filteredArchive.length} past {archiveMode === "exhibitions" ? "exhibition" : "event"}{filteredArchive.length === 1 ? "" : "s"}
                  {filteredArchive.length > 0 ? " (most recent first)" : ""}
                </div>

                {archiveMode === "exhibitions" ? (
                  <ExhibitionsByVenue
                    exhibitions={filteredArchive}
                    venuesById={venuesById}
                    onShowDetail={setDetailVenueId}
                    onReset={onReset}
                    favs={favs}
                    onToggleFav={toggleFav}
                  />
                ) : (
                  <EventList
                    events={filteredArchive}
                    venuesById={venuesById}
                    onReset={onReset}
                    favs={favs}
                    onToggleFav={toggleFav}
                  />
                )}
              </>
            )}

            {tab === "saved" && (
              <>
                {favs.size === 0 ? (
                  <div className="panel p-10 text-center space-y-3 text-sm text-ink/65">
                    <div className="text-3xl">☆</div>
                    <div>Tap the star on any event or venue to save it here.</div>
                  </div>
                ) : (
                  <div className="space-y-8">
                    {savedEvents.length > 0 && (
                      <div>
                        <div role="status" aria-live="polite" className="mb-3 text-xs text-ink/65">
                          {savedEvents.length} saved event{savedEvents.length !== 1 ? "s" : ""}
                        </div>
                        <EventList
                          events={savedEvents}
                          venuesById={venuesById}
                          onShowOnMap={onShowOnMap}
                          grouped={false}
                          favs={favs}
                          onToggleFav={toggleFav}
                        />
                      </div>
                    )}
                    {savedVenues.length > 0 && (
                      <div>
                        <div role="status" aria-live="polite" className="mb-3 text-xs text-ink/65">
                          {savedVenues.length} saved venue{savedVenues.length !== 1 ? "s" : ""}
                        </div>
                        <VenueList
                          venues={savedVenues}
                          eventfulIds={eventfulIds}
                          scrapedIds={scrapedIds}
                          onShowOnMap={onShowOnMap}
                          onShowDetail={setDetailVenueId}
                          favs={favs}
                          onToggleFav={toggleFav}
                        />
                      </div>
                    )}
                  </div>
                )}
              </>
            )}
          </>
        )}
      </main>

      <footer className="mx-auto max-w-7xl px-4 pb-10 pt-4 text-xs text-ink/65 md:px-6">
        <p>
          Listings are bot-maintained — confirm times with the venue before heading out.
          Map data © OpenStreetMap contributors.{" "}
          <button type="button" className="underline underline-offset-2 hover:text-ink"
            onClick={() => { setTab("status"); window.scrollTo({ top: 0 }); }}>
            Venue health
          </button>
        </p>
      </footer>

      {/* Venue detail panel */}
      <VenueDetail
        venueId={detailVenueId}
        venuesById={venuesById}
        upcomingEvents={upcomingEvents}
        liveExhibitions={liveExhibitions}
        onClose={() => setDetailVenueId(null)}
        onShowOnMap={onShowOnMap}
      />

      {aboutOpen && (
        <AboutDialog onClose={() => setAboutOpen(false)} />
      )}
    </div>
  );
}
