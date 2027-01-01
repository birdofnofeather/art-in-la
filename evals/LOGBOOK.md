# Eval logbook

What this is: every few days the whole system is checked against a fixed
set of questions, and the answers are written here, newest first. It
exists so that a problem which appears slowly — a venue quietly losing
half its events each week — becomes visible, which no single day's
snapshot can do.

The checks marked 🌐 compare us against the venues' own websites. Those
are the only ones that can catch us being confidently wrong; the rest
compare our code against itself and can only catch a change.

Run it yourself with `python -m scrapers.evals`.

---

## 2027-01-01 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [norton_simon] https://www.nortonsimon.org/calendar/2027/winter-2027/Eisensteins-Mexico-Thunder-over-Mexico-1933-and-Death-Day-1934-1-8-2027-430PM#2027-01-08
    - [getty_center] https://www.getty.edu/calendar/curators-tour-holy-family
    - [getty_villa] https://www.getty.edu/calendar/vtl-the-labors

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-31 — PASS

26 passed, 0 failed, 0 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-29 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **F3** Can the published list be reproduced exactly from the stored harvest? — 5 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-25 — PASS

26 passed, 0 failed, 0 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-22 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **B4** Has any individual venue lost most of its events? — 2 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - craft_in_america: 4 -> 1
    - calarts: 12 -> 3
- **E7** Are any weekly or monthly programmes still leaking onto the site? — 1 title(s) still appear several times at regular intervals. This is exactly the pattern of a standing class or tour — the thing the recurring filter exists to hide — so anything here is a filter miss.
    - [wende] HerHealing’s Monthly Sister Circle ×3

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **WARN** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-19 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **E7** Are any weekly or monthly programmes still leaking onto the site? — 1 title(s) still appear several times at regular intervals. This is exactly the pattern of a standing class or tour — the thing the recurring filter exists to hide — so anything here is a filter miss.
    - [wende] HerHealing’s Monthly Sister Circle ×3
- **F3** Can the published list be reproduced exactly from the stored harvest? — 5 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **WARN** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-16 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **B4** Has any individual venue lost most of its events? — 1 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - corita_art_center: 5 -> 0
- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-14 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 0 red and 53 yellow out of 117 venues (45% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 23 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-11 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 4 red and 63 yellow out of 112 venues (60% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 10 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-08 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 4 red and 67 yellow out of 112 venues (63% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 6 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-04 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [cerritos_center] https://www.ticketmaster.com/explore/a-merry-achi-christmas-tickets-at-cerritos-center-for-the-performing-arts
    - [calarts] https://calartsdancealumnidancegathering.splashthat.com
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Norton-Simon-the-Collector-12-4-2026-500PM#2026-12-04
- **D2** Is the status report quiet enough to be worth reading? — 3 red and 66 yellow out of 112 venues (62% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 4 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-12-02 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 3 red and 66 yellow out of 112 venues (62% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-28 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 3 red and 63 yellow out of 112 venues (59% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-26 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 2 red and 64 yellow out of 112 venues (59% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 4 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-22 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **B4** Has any individual venue lost most of its events? — 1 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - beyond_baroque: 9 -> 3
- **D2** Is the status report quiet enough to be worth reading? — 2 red and 62 yellow out of 112 venues (57% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 6 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-19 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 2 red and 60 yellow out of 112 venues (55% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-17 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **B4** Has any individual venue lost most of its events? — 1 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - museum_of_tolerance: 4 -> 1
- **D2** Is the status report quiet enough to be worth reading? — 0 red and 61 yellow out of 112 venues (54% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 7 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-13 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/regenerations-spoken-word-and-musical-hootenanny
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/women-artists-in-the-collection#2026-11-14
    - [calarts] https://timburtonscreening.splashthat.com/
- **D2** Is the status report quiet enough to be worth reading? — 0 red and 59 yellow out of 112 venues (53% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 4 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-10 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [cerritos_center] https://www.ticketmaster.com/straight-no-chaser-cerritos-california-11-13-2026/event/0B0064AB9F7237A2
    - [getty_center] https://www.getty.edu/calendar/exhibition-tour-instante-revelacion-espanol
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/zurbaran-nov-12-2026#2026-11-12
- **D2** Is the status report quiet enough to be worth reading? — 2 red and 62 yellow out of 112 venues (57% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-07 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **B3** Has the overall number of events moved sharply? — 602 events now, 303 at the last check (+99%). A big move in either direction is worth explaining: down usually means something broke, up can mean a parser has started picking up menus or past events.
- **D2** Is the status report quiet enough to be worth reading? — 1 red and 62 yellow out of 112 venues (56% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 6 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **WARN** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-04 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/huntington-u-laura-aguilars-lens
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [18th_street] https://18thstreet.org/event/revival__revival-event/
- **D2** Is the status report quiet enough to be worth reading? — 7 red and 25 yellow out of 59 venues (54% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-11-01 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **D2** Is the status report quiet enough to be worth reading? — 11 red and 19 yellow out of 59 venues (51% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-31 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [getty_center] https://www.getty.edu/calendar/grand-egyptian-museum
    - [18th_street] https://18thstreet.org/event/revival__revival-event/
    - [huntington] https://www.huntington.org/event/strange-science
- **D2** Is the status report quiet enough to be worth reading? — 7 red and 20 yellow out of 59 venues (46% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-28 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [18th_street] https://18thstreet.org/event/revival__revival-event/
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [armory_pasadena] https://armoryarts.org/calendar/events/poppy-print-guild-letterpress-art-sale
- **D2** Is the status report quiet enough to be worth reading? — 5 red and 22 yellow out of 59 venues (46% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-25 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [18th_street] https://18thstreet.org/event/revival__revival-event/
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [armory_pasadena] https://armoryarts.org/calendar/events/poppy-print-guild-letterpress-art-sale
- **D2** Is the status report quiet enough to be worth reading? — 5 red and 24 yellow out of 59 venues (49% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-22 — WARN

22 passed, 0 failed, 4 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/chinese-patchwork-ancient-traditions-and-current-expressions
    - [18th_street] https://18thstreet.org/event/revival__revival-event/
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **B4** Has any individual venue lost most of its events? — 1 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - lacma: 8 -> 2
- **D2** Is the status report quiet enough to be worth reading? — 5 red and 22 yellow out of 59 venues (46% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-19 — WARN

22 passed, 0 failed, 4 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/class-series-drawing-huntington
    - [hammer] https://hammer.ucla.edu/programs-events/2026/after-hours-tour-phil-chang-five-centuries-works-paper-grunwald-center-70-part
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **B4** Has any individual venue lost most of its events? — 2 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - lacma: 20 -> 8
    - autry: 4 -> 1
- **D2** Is the status report quiet enough to be worth reading? — 5 red and 24 yellow out of 59 venues (49% flagged). If almost everything is flagged every day, the report stops being information and becomes noise you learn to skip — which is how the real failures get missed.
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **WARN** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-16 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [calarts] https://muralreception.splashthat.com/
    - [huntington] https://www.huntington.org/event/restore-explore-forest-bathing
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-13 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 5 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [fowler] https://fowler.ucla.edu/events/lunch-learn-ancient-west-mexica-ceramics/?occurrence=2026-10-15
    - [huntington] https://www.huntington.org/event/chinese-medicinal-garden-open-house
    - [18th_street] https://18thstreet.org/event/citizen-artist-reading-group-oct18/

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-10 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 5 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [18th_street] https://18thstreet.org/event/citizen-artist-reading-group-oct18/
    - [fowler] https://fowler.ucla.edu/events/special-program-uhengaparaoa-taonga-tuku-iho-ancestral-gifts-contemporary-maori-art/?occurrence=2026-10-10
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-07 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [fowler] https://fowler.ucla.edu/events/special-program-uhengaparaoa-taonga-tuku-iho-ancestral-gifts-contemporary-maori-art/?occurrence=2026-10-10
    - [huntington] https://www.huntington.org/event/autumn-festival
    - [18th_street] https://18thstreet.org/event/citizen-artist-reading-group-oct18/
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-04 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/autumn-festival
    - [fowler] https://fowler.ucla.edu/events/special-program-uhengaparaoa-taonga-tuku-iho-ancestral-gifts-contemporary-maori-art/?occurrence=2026-10-10
    - [18th_street] https://18thstreet.org/event/citizen-artist-reading-group-oct18/
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-10-01 — PASS

26 passed, 0 failed, 0 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-28 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/music-rose-garden
    - [fowler] https://fowler.ucla.edu/events/mind-body/?occurrence=2026-10-02
    - [museum_of_tolerance] https://museumoftolerance.com/event/wtt-speaker-harry-davids
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-25 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **F3** Can the published list be reproduced exactly from the stored harvest? — 3 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-22 — WARN

23 passed, 0 failed, 3 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/edmund-de-waal-Josh-Kun
    - [fowler] https://fowler.ucla.edu/events/mind-body/?occurrence=2026-10-02
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **B4** Has any individual venue lost most of its events? — 1 venue(s) are now publishing 40% or less of what they published at the last check. A venue can legitimately empty out at the end of a season, so this is a prompt to look rather than a verdict.
    - lacma: 21 -> 7
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **WARN** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-19 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 5 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/music-rose-garden
    - [fowler] https://fowler.ucla.edu/events/special-program-first-year-experience-block-party-2/?occurrence=2026-09-20
    - [human_resources] https://www.h-r.la/event/killer-of-sheep/
- **F3** Can the published list be reproduced exactly from the stored harvest? — 6 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-16 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/race-power-early-los-angeles-conversation-dan-lynch
    - [fowler] https://fowler.ucla.edu/events/special-program-first-year-experience-block-party-2/?occurrence=2026-09-20
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-13 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/race-power-early-los-angeles-conversation-dan-lynch
    - [fowler] https://fowler.ucla.edu/events/special-program-first-year-experience-block-party-2/?occurrence=2026-09-20
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
- **F3** Can the published list be reproduced exactly from the stored harvest? — 5 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-10 — PASS

26 passed, 0 failed, 0 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-07 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [fowler] https://fowler.ucla.edu/events/special-program-first-year-experience-block-party-2/?occurrence=2026-09-20
    - [huntington] https://www.huntington.org/event/chinese-medicinal-garden-open-house
    - [18th_street] https://18thstreet.org/event/intersection-with-raida-adon/

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-04 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 4 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [fowler] https://fowler.ucla.edu/events/special-program-first-year-experience-block-party-2/?occurrence=2026-09-20
    - [huntington] https://www.huntington.org/event/hummingbirds-huntington
    - [18th_street] https://18thstreet.org/event/intersection-with-raida-adon/

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-09-01 — WARN

25 passed, 0 failed, 1 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/reading-octavia-e-butlers-lost-novel
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [armory_pasadena] https://armoryarts.org/calendar/events/nurtured-flames-curatorial-walkthrough-with

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-08-31 — FAIL

23 passed, 1 failed, 2 need watching, 0 could not run.

### What is broken

**D1 — Is the status report calling anything healthy that clearly is not?**

1 venue(s) are reported green while publishing nothing at all. A monitor that reports a silent venue as healthy is worse than no monitor, because it actively tells you not to look.

- museum_of_tolerance

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/reading-octavia-e-butlers-lost-novel
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [armory_pasadena] https://armoryarts.org/calendar/events/nurtured-flames-curatorial-walkthrough-with
- **F3** Can the published list be reproduced exactly from the stored harvest? — 1 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **FAIL** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-08-31 — FAIL

25 passed, 1 failed, 0 need watching, 0 could not run.

### What is broken

**D1 — Is the status report calling anything healthy that clearly is not?**

1 venue(s) are reported green while publishing nothing at all. A monitor that reports a silent venue as healthy is worse than no monitor, because it actively tells you not to look.

- museum_of_tolerance

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **FAIL** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Done by hand rather than by the scheduled session, which turned out to be unable to save its work at all (see the watchlist — the schedule has been deleted).

Checked against the venues' own websites: 21 of 23 sampled events were found on the page they link to (91%), 20 of 23 had their date visible, 2 of 25 links could not be opened. Both dead links are the Huntington and Norton Simon, which block automated requests and are known cases.

Fixed one thing: the Museum of Tolerance was being reported healthy while its page on the site was empty. It sat just under every alarm at once — two silent days where the alarm needs three, no upcoming dates on its own website so the page comparison declined to judge, and nothing scraped that day so the 'scraped something but published nothing' check did not apply. A venue showing visitors nothing is now never reported as healthy. Of the seventeen venues currently publishing nothing, sixteen were already flagged, so this adds one venue rather than a wave of noise.

Note: check D1 still shows as failed in this entry. That is expected — the status report it reads was built by this morning's scrape, before the fix. It will clear when tonight's scrape rebuilds it.

Also triggered the nightly scrape by hand: it had not run today and the site was showing yesterday's listings. Data is now 1.6 hours old.

Left alone deliberately: the ten venues that were already silent before this work began, and the two dead links above, which are the venues' own blocking rather than our fault.

---

## 2026-08-30 — WARN

24 passed, 0 failed, 2 need watching, 0 could not run.

### Nothing is broken

Every check that can fail, passed.

### Worth watching

- **A3** Do the links we publish still work? — 3 of 25 sampled links could not be opened. Some venues block automated requests while working fine in a browser, so a handful is expected; a lot means we are sending people to pages that no longer exist.
    - [huntington] https://www.huntington.org/event/chinese-tour-this-land-is
    - [norton_simon] https://www.nortonsimon.org/calendar/2026/fall-2026/Manets-Execution-of-Maximilian-Exhibition-in-Context-11-14-2026-500PM#2026-11-14
    - [armory_pasadena] https://armoryarts.org/calendar/events/nurtured-flames-curatorial-walkthrough-with
- **F3** Can the published list be reproduced exactly from the stored harvest? — 2 event(s) differ between what is published and what the rules produce from the stored harvest. Small differences are normal — dates move on between the scrape and this check — but a large number means something edited the published file directly, and the next scrape would silently throw that edit away.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. 1 of them found a problem — those are listed above.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **WARN** |
| `B1`  | Has any of our record of past events been lost? | **PASS** |
| `B2`  | Did events that had not happened yet disappear from the site? | **PASS** |
| `B3`  | Has the overall number of events moved sharply? | **PASS** |
| `B4`  | Has any individual venue lost most of its events? | **PASS** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **WARN** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

Automatic run from GitHub Actions.

---

## 2026-08-30 — PASS

22 passed, 0 failed, 0 need watching, 1 could not run.

### Nothing is broken

Every check that can fail, passed.

### Checked against the outside world

3 of these checks compared us against the venues' own websites rather than against our own code. They all passed.

### Every check

| | Check | Result |
|---|---|---|
| `A1` 🌐 | Do the events we publish actually appear on the venue's own page? | **PASS** |
| `A2` 🌐 | Does each event's date actually appear on the venue's page? | **PASS** |
| `A3` 🌐 | Do the links we publish still work? | **PASS** |
| `B0`  | How has the data changed since the last check? | **----** |
| `C1`  | Does the safety gate still refuse to publish obviously broken data? | **PASS** |
| `C2`  | Do the text-quality rules still catch unreadable text? | **PASS** |
| `C3`  | Are the curation decisions you made on purpose still holding? | **PASS** |
| `D1`  | Is the status report calling anything healthy that clearly is not? | **PASS** |
| `D2`  | Is the status report quiet enough to be worth reading? | **PASS** |
| `D3`  | Are the written expectations still sensible? | **PASS** |
| `E1`  | Is any published text still garbled? | **PASS** |
| `E2`  | Does the same event appear more than once? | **PASS** |
| `E3`  | Does every event belong to a venue we actually know about? | **PASS** |
| `E4`  | Are we still advertising events that already happened? | **PASS** |
| `E5`  | Does every event have a date? | **PASS** |
| `E6`  | How many events could we not put into any category? | **PASS** |
| `E7`  | Are any weekly or monthly programmes still leaking onto the site? | **PASS** |
| `F1`  | Is the daily scrape still running? | **PASS** |
| `F2`  | Did the last run manage to publish? | **PASS** |
| `F3`  | Can the published list be reproduced exactly from the stored harvest? | **PASS** |
| `F4`  | Does the test suite still pass? | **PASS** |
| `F5`  | Do the curation rules still agree with their own examples? | **PASS** |
| `G1`  | Can these checks still detect a problem when there is one? | **PASS** |

---
### Notes from this run

BASELINE CYCLE. The check suite itself was built this session, so this is the starting point rather than a routine run. Run against the nightly scrape's own data, not a local one — many venues refuse requests from this sandbox's address while allowing GitHub's servers, so local numbers were an artefact.

Verification against the venues' own websites: 22 of 23 sampled events were found on the page they link to (96%), 21 of 23 had their date visible (91%), 2 of 25 links could not be opened (8%). This is the first time anything in the project has checked that what we publish is real.

Four problems found and fixed this cycle:
1. Wende Museum's weekly picture-book workshop appeared three times on the site. The filter that hides weekly programmes required every gap between dates to be near-identical; this one skipped a week (14, 7, 7 days) so the whole series escaped. Getty's standing Exhibition Tour was leaking the same way.
2. LMU's Laband Gallery was reported healthy while showing visitors nothing — it scraped events but published none of them.
3. The status report was flagging 59% of venues, which is the point at which people stop reading it. Fifteen flags were the known exhibitions gap repeated daily; it is now counted once. Twelve were drift judged against a two-day-old average.
4. A clean run where one check had no data yet was headlined SKIP, which reads like a failure.

Nothing parked. Nothing needing the owner urgently; two judgement calls recorded on the watchlist.

---

