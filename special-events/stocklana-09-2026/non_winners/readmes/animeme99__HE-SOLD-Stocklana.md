<div align="center">

<img src="assets/artwork/eye-seal-v9.webp" width="88" alt="HE SOLD. Odyssey eye emblem">

# HE SOLD. — Stocklana

### Paper hands? Check the receipts.

**A read-only Solana exit explorer for stock-paired memecoins.**

Public address → scoped report → shareable receipt.

[Judge walkthrough](docs/judges-guide.md) · [Project Info](docs/project-info.md) · [Architecture & scope](docs/architecture.md) · [Asset gallery](assets/README.md)

**SAMPLE evaluation edition · No wallet connection · No signing**

</div>

![HE SOLD. home — offline SAMPLE edition](assets/screenshots/home.png)

## The idea

Selling a memecoin is one event. Understanding that exit is a story: what did you receive, what was your known cost, and what did the available market evidence show afterward?

HE SOLD. brings that story to the **stock-paired memecoin** niche on Solana. It presents supported exits in an illustrated Odyssey, with a fictional Oracle and receipts built around readable numbers. Stock tokens are the quote side of supported pairs; the product is not a stock portfolio tracker.

## Try it in two minutes

1. Download this repository using **Code → Download ZIP**, then extract it.
2. Open **`demo/index.html`** in Chrome or Edge. No installation or API key is needed.
3. Choose an example report from the home screen. Explore **Paperhand**, **Roundtrip** and **Gained**, inspect a token and download a SAMPLE receipt.

Optional: serve the folder locally with `python -m http.server 8080 --bind 127.0.0.1`, then open `http://127.0.0.1:8080/demo/`.

The demo uses synthetic examples and blocks network connections. Pasting a real address does not run a live scan. Local image export is available; creating a cross-device public snapshot link requires the private service.

## What makes the experience distinctive

| Feature | What the judge can inspect |
| --- | --- |
| Stock-paired focus | Memecoin exits expressed in their stock-token quote context |
| Three outcome lenses | Paperhand, Roundtrip and Gained report views |
| Honest evidence | Unknown basis stays unknown; references carry qualifications |
| Read-only journey | No login, wallet connection, signature or custody |
| Odyssey presentation | Existing blue/orange artwork, gold details and a fictional Oracle |
| Shareable receipts | Local downloadable SAMPLE cards |
| Motion controls | Pause motion and system reduced-motion support |

![Synthetic example report](assets/screenshots/report.png)

## Stocklana relevance

Tokenized-stock quote assets create a different context for memecoin activity. HE SOLD. helps users read that activity through a familiar social format: a receipt about an exit. It makes the quote asset and report scope explicit instead of presenting every amount as an unqualified dollar profit.

This submission is independent; its name does not assert a partnership or endorsement from Stocklana, stock issuers or the companies represented by token identifiers.

## Architecture at a glance

```mermaid
flowchart LR
  A[Public Solana address] --> B[Private read pipeline]
  B --> C[Evidence-qualified report]
  C --> D[Odyssey browser interface]
  D --> E[Explicit share or download]
  S[Synthetic SAMPLE report] --> D
```

The full implementation uses a Python/FastAPI service, background processing and a browser UI written in JavaScript, HTML and CSS. This repository distributes the **presentation edition**: the demo bundle, selected artwork and evaluation documentation. Private processing and operations are outside this package. See [architecture and boundaries](docs/architecture.md).

## Repository guide

| Path | Purpose |
| --- | --- |
| `demo/index.html` | Self-contained interactive SAMPLE interface; browser presentation source is inspectable |
| `assets/screenshots/` | Captures of this evaluation demo and a downloaded example receipt |
| `assets/artwork/` | Selected Odyssey visual assets |
| `docs/project-info.md` | Submission-form copy within 280/5,000-character limits |
| `docs/judges-guide.md` | A concise walkthrough and evaluation checklist |
| `docs/architecture.md` | Public system overview and scope boundaries |
| `docs/verification.md` | Checks actually performed on this package |
| `NOTICE.md` | Presentation assets and third-party attribution |

## Evidence and limits

**Available here:** an interactive offline presentation, synthetic report examples, inspectable browser code, artwork and documentation.

**Not established by this package:** live-provider correctness, exhaustive wallet history, historical stock-token adjustments, production deployment qualification or real-device certification. Backend calculations and data coverage need separate evidence. A later observed price is neither a guaranteed executable price nor a whole-market all-time high; an opportunity comparison is not a realized loss.

The Oracle is scripted fiction. No runtime AI produces report facts. This repository does not offer trading, custody, tax reporting or stock ownership verification.

## Public source boundary

This is a fresh, curated repository. It intentionally excludes the private backend, transaction reconstruction and accounting engine, provider adapters, host configuration, credentials, databases, internal planning material and the original repository history. Browser presentation code is public in the demo bundle. This selective release is not a claim that the whole product is open source.

## Assets and attribution

See the [asset gallery](assets/README.md) and [notice](NOTICE.md). Artwork is supplied for project presentation; inclusion does not grant a blanket license to third-party marks. No font binaries are distributed.
