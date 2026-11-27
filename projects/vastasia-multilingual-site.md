# VASTASIA multilingual consulting website

## Problem

The project required a fast multilingual presentation site whose essential content remains readable and indexable without client-side translation or a runtime backend.

## Delivered solution

- A static-generation workflow producing Romanian, English, French, German, and Spanish pages.
- Fifty generated pages with localized titles, descriptions, canonical links, language alternates, navigation, visible FAQs, and structured data grounded in displayed content.
- Shared content, enrichment, SEO, styling, and interaction modules.
- A dependency-free Node.js build and validation pipeline.
- Separate production and preview outputs; the preview is explicitly marked `noindex`.
- Hostinger-ready output, sitemap and robots controls, and a GitHub Pages preview workflow.
- A consent-conscious map interaction that loads the external map only after the visitor requests it.
- A contact flow that prepares an email locally and never claims that a server delivered it.

## Technology

Semantic HTML, responsive CSS, vanilla JavaScript, Node.js build scripts, structured data, GitHub Actions, GitHub Pages preview, and Hostinger-compatible static delivery.

## Engineering trade-off

The site uses pre-rendered localized HTML instead of runtime translation. That increases generated files but improves resilience, crawlability, and the ability to validate every language route before release.

## Verification boundary

The build validates translations, links, assets, and tracking exclusions. Search indexing, ranking, and third-party search presentation remain external outcomes and are not guaranteed.

## Public status

The implementation already has a public preview repository. Production-domain and brand-owner approvals remain separate from source publication.
