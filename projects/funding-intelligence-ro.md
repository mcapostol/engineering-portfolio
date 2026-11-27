# Funding Intelligence Platform

## Problem

Public-funding discovery is fragmented across programmes, guides, changing deadlines, and eligibility rules. The platform organizes official-source evidence into a traceable workflow for initial matching, financial simulation, document readiness, and consultant handoff.

## Implemented engineering scope

- A Node.js service with file-backed development storage and PostgreSQL support.
- An explainable matching model that separates source facts, interpretation, estimates, and items requiring review.
- Versioned eligibility rules, programme records, source-monitoring workflows, and review queues.
- Applicant profiles, saved matches, project workspaces, document versions, readiness indicators, and audit history.
- Upload controls for extension, file signature, checksum, retention metadata, and expiring single-use download links.
- Organization-scoped records and roles for owner, administrator, member, and reviewer workflows.
- Configurable identity, transactional email, subscription, storage, and payment boundaries.
- Automated domain, repository, migration, API, UI, security, accessibility, and operational tests.

## Technology and design choices

| Area | Choice | Why it matters |
| --- | --- | --- |
| Runtime | Node.js 20+ | One runtime for API, domain services, jobs, and validation tooling |
| Data | PostgreSQL with a local file-mode adapter | Production-grade relational model with a low-friction local profile |
| Documents | Local development driver and private object-storage adapter | Keeps persistence replaceable and avoids coupling business rules to storage |
| Identity | Server-side sessions and an OIDC/PKCE integration boundary | Supports local verification while preserving a path to managed identity |
| Quality | Targeted Node tests plus browser checks | Exercises rules, migrations, endpoints, UI contracts, accessibility, and critical flows |
| Operations | Production configuration guard, health counters, backup/restore procedures | Converts deployment assumptions into explicit startup and recovery checks |

## Important trade-off

Eligibility is intentionally presented as a traceable estimate rather than an official decision. The design favors evidence, versioning, and human review over an opaque score. This reduces false confidence when programme guidance changes.

## Verification boundary

The source contains a broad tested implementation, but public multi-organization onboarding, live third-party configuration, antivirus/DLP, and operational production verification remain environment-dependent. No claim is made that a local or test environment is a verified public service.

## Public portfolio artifact

Production source remains private. The companion [Funding Deadline Monitor](funding-deadline-monitor/) is an original clean-room sample demonstrating deterministic input validation, deadline classification, and testability with synthetic records.
