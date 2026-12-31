# PSD3 and Payment Services Regulation (PSR) Tracker — Files 2023/0209 (COD) and 2023/0210 (COD)

A personal, open tracker for the new EU rules on payments: the **Payment Services Regulation (PSR)** and the **third Payment Services
Directive (PSD3)**. They replace PSD2 and the E-money Directive, and cover fraud and refunds, the name check, open banking, strong authentication,
licences for payment institutions, and access to bank accounts and cash. The tracker follows publication, the technical standards of the
European Banking Authority (EBA) and the Dutch law that must follow.

> **Built from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).**
> The files this repo follows are set once in [`tracker.yaml`](tracker.yaml). The acts are adopted, so the pages follow the
> **post-adoption profile** in the [reporting standard](docs/reporting-standard.md): who fills in and applies the law, not who negotiated it.

> **Scope.** This repo tracks **two files as one subject: `2023/0210 (COD)` (PSR)** — Commission proposal **COM(2023) 367 final** — and
> **`2023/0209 (COD)` (PSD3)** — **COM(2023) 366 final** — both of 2023-06-28.
> It is **not** financial data access (FiDA, `2023/0205`), the digital euro (`2023/0212`), the legal tender of cash (`2023/0208`), instant payments
> (Regulation (EU) 2024/886), MiCA or DORA. See [`tracker.yaml`](tracker.yaml) (`file_id` vs `keep_apart`).

**Current status (snapshot, see [`STATUS.md`](STATUS.md) for the live version):** PSD3 and the PSR are **adopted and signed (16 December 2026) but not yet published**, so no date is fixed. The PSR applies **21 months after entry into force**; PSD3 must be national law by then. Until that day PSD2 and the E-money Directive apply.

---

## How this repo is organised

The repo deliberately separates three layers so that links stay stable over time:

| Layer | Folder | What it is | Mutable? |
|---|---|---|---|
| **Primary sources** | [`sources/`](sources/) | Register of every official document, with links to authoritative copies | append-only |
| **Operative-text extracts** | [`extracts/`](extracts/) | Plain text: [`adopted/`](extracts/adopted/) the signed acts, [`commission/`](extracts/commission/) the proposals, [`parliament/`](extracts/parliament/) the first reading, [`prior-law/`](extracts/prior-law/) PSD2 and the E-money Directive, [`implementation/`](extracts/implementation/) standards of the EBA (none yet) | versioned |
| **Analysis** | [`docs/`](docs/) | The human-readable analysis that links *to* the layers above | living |

### Navigation

- **[`STATUS.md`](STATUS.md)** — where the file stands right now (one screen).
- **[`TIMELINE.md`](TIMELINE.md)** — full chronology, every entry linked to a source.
- **[`docs/summary.md`](docs/summary.md)** — the plain-language summary, with [what the articles say](docs/summary.md#obligations).
- **[`docs/provisions/`](docs/provisions/)** — one page per subject, for example [bank impersonation](docs/provisions/impersonation-fraud.md), [name check](docs/provisions/verification-of-payee.md) and [open banking](docs/provisions/open-banking.md).
- **[`docs/provisions/transition-application.md`](docs/provisions/transition-application.md)** — when the rules apply, and the transition for existing companies.
- **[`docs/provisions/data-protection.md`](docs/provisions/data-protection.md)** — the relation with the GDPR.
- **[`docs/pipeline.md`](docs/pipeline.md)** — the 18 mandates of the EBA, delegated acts, consultations, reports and planned steps.
- **[`docs/what-changed.md`](docs/what-changed.md)** — PSD2 against the new acts, and the proposal against the adopted text.
- **[`docs/netherlands.md`](docs/netherlands.md)** — Dutch law, supervisors, figures on bank helpdesk fraud and Dutch positions.
- **[`docs/fault-lines.md`](docs/fault-lines.md)** — what is contested now, by whom and why it matters.
- **[`docs/stakeholders.md`](docs/stakeholders.md)** — positions of parties outside the institutions.
- **[`docs/institutional-positions.md`](docs/institutional-positions.md)** — who applies the acts, and how the institutions stood in the negotiation.
- **[`docs/instruments/related-instruments.md`](docs/instruments/related-instruments.md)** — replaced, amended and related law.
- **[`docs/reporting-standard.md`](docs/reporting-standard.md)** — how the status pages are written.
- **[`sources/README.md`](sources/README.md)** — the document register.
- **Dutch memo** (private; needs access) — [Memo PSD3 en PSR: stand van zaken 31 december 2026](https://claude.ai/artifact/WEusdG4sHBcPa3pyHSa2Vv)

---

## Linking conventions

1. **Relative links only.** Never link to `github.com/...` absolute URLs inside the repo — relative
   paths survive renames, forks and a move to a private mirror.
2. **Deep-link into extracts, not PDFs.** GitHub's PDF viewer does not support reliable
   `#page=` anchors, so to point at a specific article use the markdown extract's heading anchor,
   e.g. `extracts/adopted/PSR_authorisation-liability-art50-66.md#article-60-2`.
3. **Source PDFs are committed in `sources/`.** The register also records the authoritative URL of each document. See
   [`NOTICE`](NOTICE) §2. The markdown extracts in [`extracts/`](extracts/) are the *linkable* working copies — link
   `extracts/...md#anchor`, not `sources/...pdf#page`.

## Naming convention for documents

`<INSTITUTIONAL-ID>_<short-description>_<ISO-date>.<ext>` — the stable document number first,
ISO date last, so chronological sort always works
(e.g. `COM-2023-367_psr-proposal_2023-06-28`).

## Contributing / adding a document

Open an issue using [`.github/ISSUE_TEMPLATE/new-document.md`](.github/ISSUE_TEMPLATE/new-document.md),
or run the `register-document` skill: it adds the entry to [`data/documents.yaml`](data/documents.yaml)
and regenerates the register row in [`sources/README.md`](sources/README.md). A draft or final implementing measure also gets a text
version; see the [guide](extracts/implementation/_TRANSCRIPTION_GUIDE.md).

---

## Reusing this template for another EU file

This repo was made from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).
To track a different file: *Use this template* → fill `tracker.yaml` → run `python3 bootstrap.py` →
follow the template's `SETUP.md`.

## Disclaimer & licence

This is a **personal project** published in a personal capacity. It is **not legal advice** and does
**not** represent the views of any employer. See **[`DISCLAIMER.md`](DISCLAIMER.md)**.

- Original analysis and commentary in this repo: licensed under **CC BY 4.0** — see [`LICENSE`](LICENSE).
- EU documents and third-party works are **not** covered by that licence — see [`NOTICE`](NOTICE).
