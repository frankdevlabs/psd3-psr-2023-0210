# Reporting standard — how the status pages are written

The spec for [`STATUS.md`](../STATUS.md) and the pages in `docs/`. The trackers in this family share one principle:
**current state first, history elsewhere**. A reader must be able to see where the file stands in one screen, without
reading how it got there. [`STATUS.template.md`](../STATUS.template.md) is the blank copy.

The two acts are **adopted and signed**, so this repo uses the **post-adoption profile**: the actors are those who fill in and apply
the law, not those who negotiated it. They are **not in the Official Journal yet**: numbers and dates stay open until publication.
Write "months after entry into force", never a calculated date as if it were fixed.

## Writing rules

1. **Current state first.** The first sentence of every field, section and page says what is true now.
2. **One or two sentences per field.** Key fact in bold, then the date, then the links.
3. **Replace, do not append.** New information overwrites the old. No "update:", no chains of dates, no "previously".
4. **History has its own place.** The superseded state moves to [`TIMELINE.md`](../TIMELINE.md) or to `## History` at the bottom of the page.
5. **Remove expectations once they are met or missed.** "Expected in Q3" does not survive Q3.
6. **Event date, not detection date.** Use the date on the document. The day the tracker noticed it belongs in `docs/triage/`.
7. **Mark what is not confirmed:** "reported, not confirmed", with the source.
8. **No provenance stories.** How a document was found or downloaded belongs in the register or in `docs/triage/`.
9. **Say what is not decided.** "No date set" and "none adopted" are useful facts.
10. **Plain words, short sentences.** Explain an abbreviation on first use. One fact per bullet.
11. **Same claim, same words.** The status line in `README.md`, `STATUS.md` and `docs/summary.md` must agree.

## What goes where

| Place | Holds |
|---|---|
| [`STATUS.md`](../STATUS.md) | Now, in one screen |
| [`TIMELINE.md`](../TIMELINE.md) | Every dated event, with a source |
| [`docs/pipeline.md`](pipeline.md) | The 18 mandates of the EBA, delegated acts, consultations, reports and planned steps |
| [`docs/netherlands.md`](netherlands.md) | The Dutch bill, supervisors, figures on fraud, positions |
| [`docs/provisions/`](provisions/) | One page per subject |
| [`docs/what-changed.md`](what-changed.md) | The full comparison; `STATUS.md` holds the headline rows |
| [`extracts/adopted/`](../extracts/adopted/) | The signed texts, per subject; quote from here |
| [`extracts/implementation/`](../extracts/implementation/) | Draft and final standards and guidelines of the EBA; delegated acts |
| [`extracts/commission/`](../extracts/commission/) | The proposals of 2023 |
| [`extracts/parliament/`](../extracts/parliament/) | First reading of 2024 and the amendment of December 2026 |
| [`extracts/prior-law/`](../extracts/prior-law/) | PSD2 and the E-money Directive, the law that applies now |
| [`docs/fault-lines.md`](fault-lines.md) | What is contested, by whom, why it matters |
| [`docs/triage/`](triage/) | How a tracker finding was judged |

## `STATUS.md`: fixed section order

1. `# Status snapshot — …` with the **dashboard table** and the not-legal-advice note
2. `## One-line status`: at most three lines, ending with a link to `TIMELINE.md`
3. `## Where each institution stands`
4. `## Next milestones to watch`
5. `## What changed in the latest text vs earlier reporting`

**Dashboard.** Six rows: **Instruments** · **Status** · **Legal basis** · **From when** (rename to **Applies from** when the act is published and the date is fixed; the deadline radar reads that row) ·
**Latest live workstream** · **As of**.

**Institutions.** One block each for **Parliament and Council** (until publication in the Official Journal), the **Commission**
(delegated acts, enforcement of large platforms), the **EBA**, the **EDPB and EDPS**, and the **Netherlands** (bill, supervisors), always with
the same five fields:

- **Stage** — where this actor is now
- **Latest act** — its newest document or event, with links
- **Owner** — who is responsible
- **Position** — its stance in one line
- **Next** — its next expected step

Advisory bodies follow in a table: `Body | Latest act (date) | Position`.

**Milestones.** Forward-looking only, one line each, date in bold at the start. Remove a line once it has happened and add the event to
`TIMELINE.md`.

**What changed.** Two tables: **PSD2 and E-money Directive → PSR and PSD3** (`Provision | Current law | Adopted act`), and **Commission
proposal → adopted text** (`Provision | Proposal 2023 | Adopted act`). "Current law" is PSD2 and the E-money Directive until the day the PSR
applies. Never put an old rule in the column for the new text. Link the provision to its page and the text to its extract.

## Provision pages: fixed shape

`**Tracked because:**` one sentence → `## Where it stands` (a bullet per actor) → the rules and their explanation → pending changes →
open questions → `## History`. A section without content is left out.

## Headings and columns that scripts read

Keep these exactly as they are. The deadline radar and the daily tracker look for them.

- `## Next milestones to watch`, with unchecked `- [ ]` items and full dates (`25 February 2027`).
  Never put a **past** date in an open milestone, not even as provenance: the script reads it as an overdue deadline
- the dashboard row `| **As of** | **DD Month YYYY** (= …) |`
- in [`docs/pipeline.md`](pipeline.md), `## Consultation status table` with the columns `Instrument`, `Closes` and `Status`; open rows say **Open**
- explicit anchors (`<a id="…">`), because other pages link to them

## Linking

- **Internal** link first: a `docs/` page or an `extracts/` anchor, otherwise the row in [`sources/README.md`](../sources/README.md).
  Relative paths only. Do not link to a page inside a PDF; GitHub cannot open it there.
- **External** link second: the authoritative URL from [`data/documents.yaml`](../data/documents.yaml). Do not invent URLs.
- CI checks links with lychee; hosts that block bots are listed in [`lychee.toml`](../lychee.toml).

## "As of"

**As of** is the date of `last_run` in [`data/tracker-state.yaml`](../data/tracker-state.yaml). The daily tracker keeps it in sync. It
says when the sources were last checked, **not** that the text was reviewed that day.

## Where each update lands

| New information | `STATUS.md` | Also update |
|---|---|---|
| **Publication in the Official Journal** | Dashboard, status line, all blocks: numbers, entry into force, application. Milestones with full dates | See [the list below](#publication) |
| The EBA opens a consultation | EBA **Latest act**; a milestone for the closing date | pipeline (consultation table and mandates), extract in `extracts/implementation/`, provision page, `sources/README.md`, `TIMELINE.md` |
| A consultation closes | Remove the milestone | pipeline (consultation table) |
| The EBA or the Commission adopts a standard, guideline or delegated act | EBA or Commission **Latest act** | the same pages, and the final text as an extract |
| The EBA publishes its roadmap | EBA **Next**; milestones | pipeline (awaited, planned), `TIMELINE.md` |
| The EDPB or the EDPS says something about payments | EDPB **Latest act** | `docs/provisions/data-protection.md`, `docs/institutional-positions.md`, `TIMELINE.md` |
| A Dutch consultation, bill, advice or decree | Netherlands **Stage**, **Latest act**, **Next** | `netherlands.md`, pipeline, `sources/README.md`, `TIMELINE.md` |
| Another act or proposal changes the PSR or PSD3 | what-changed tables | `what-changed.md`, provision page, `TIMELINE.md` |
| A corrigendum | Dashboard **Status** | `extracts/adopted/`, `TIMELINE.md` |
| A procedural step in another file | Nothing | — |
| An opinion or position | Advisory table | `stakeholders.md` or `fault-lines.md` |

Any change to a count or a stage: check `README.md` and `docs/summary.md` too.

<a id="publication"></a>
### At publication in the Official Journal

1. Register both acts in [`data/documents.yaml`](../data/documents.yaml) and commit the PDFs in `sources/adopted/`.
2. Make the texts again from the Official Journal and compare them with the signed texts ([rules](../extracts/adopted/CLAUDE.md)).
3. Fill in [`tracker.yaml`](../tracker.yaml): numbers, entry into force, application, `eli`.
4. Put the dates in [`transition-application.md`](provisions/transition-application.md) and copy them to the pipeline and the milestones.
   Dates that the act itself prints go before our own calculation.
5. Update the status line in `README.md`, `STATUS.md` and `docs/summary.md`, and the scope text in `CLAUDE.md`.
6. Add the two acts to the query of T1-02 in `tracker.yaml` and in the prompt of the daily tracker, so that acts based on them are found.
