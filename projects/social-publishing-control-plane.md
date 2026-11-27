# Social Publishing Control Plane

## Problem

Content automation must preserve editorial control, source traceability, and platform-policy compliance. This application turns approved website content into a reviewable editorial queue without relying on unofficial APIs or browser automation.

## Implemented engineering scope

- An HTTPS crawler with an allowlist, robots and sitemap handling, canonicalization, page limits, SSRF controls, and explicit back-off on access or rate-limit responses.
- Source evidence stored alongside each proposed post: URL, title, excerpt, and crawl timestamp.
- Local classification of evergreen and time-sensitive material; sensitive items are excluded from automatic publication.
- Template-based Romanian copy and locally rendered square imagery.
- A single-administrator review interface covering sources, calendar, previews, branding, settings, health, and manual export.
- SQLite migrations, backup workflow, scheduled jobs, protected CLI/endpoint triggers, and structured logs.
- Mock publishing as the default, with separately configured official OAuth/API adapters for live use.
- Encrypted token storage and a default-off autopilot state.

## Technology

TypeScript, Node.js, Express, EJS, SQLite, Cheerio, Sharp, Zod, structured logging, cron scheduling, Vitest, and Supertest.

## Safety model

The application stores no social-network passwords. A mock adapter cannot publish externally. Live publishing requires official platform authorization and explicit configuration; unsupported LinkedIn automation falls back to manual export.

## Verification boundary

The implementation has build, lint, unit, and integration commands. Public platform access still depends on provider approval, scopes, and live credentials. The portfolio intentionally excludes tokens, private content, and production configuration.

## Publication recommendation

Publish this architecture case study and a separate synthetic adapter example rather than the operational source until its repository history, asset rights, and live-provider configuration have been reviewed.
