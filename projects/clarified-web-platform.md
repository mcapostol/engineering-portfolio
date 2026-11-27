# Clarified web platform

## Problem

The web presence combines corporate information, service pages, knowledge material, case studies, campaign pages, and an IT microsite. The engineering challenge is to preserve production structure while making changes reviewable and redeployable.

## Implemented scope

- Responsive HTML/CSS and vanilla JavaScript across corporate and service areas.
- Server-rendered PHP entry points where campaign behavior requires them.
- Multilingual content resources and shared frontend scripts.
- Search assets including sitemap, robots policy, structured content, and verification files.
- Organized knowledge and case-study sections.
- Versioned delivery slices for navigation, performance, contact consolidation, media indexing, and campaign activation.
- A production-export workflow that mirrors the hosting document root for review and controlled redeployment.

## Technology

HTML5, responsive CSS, vanilla JavaScript, PHP, JSON localization, conventional static-hosting assets, and Hostinger-compatible deployment.

## Engineering trade-off

Preserving the hosting document-root layout reduces deployment translation risk but makes it especially important to separate generated deliveries, active source, and production backups. The portfolio therefore describes the architecture without publishing the production export.

## Verification boundary

The operational working copy contains active delivery material and must remain private until a clean canonical release, asset-rights review, and secret scan are complete.

## Publication recommendation

Publish this case study and selected screenshots. Do not make the current production-export repository public.
