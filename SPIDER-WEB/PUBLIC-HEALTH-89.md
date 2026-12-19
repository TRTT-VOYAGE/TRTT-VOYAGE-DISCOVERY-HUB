# Spider Web — Public Fleet Health Check

**Owner:** ABU TAHER — ASHES KING  
**Observed:** 2026-12-19 UTC  
**Scope:** 89 public, non-fork repositories only. No private repository identity or metadata is included.

## Classification rule

- **ACTIVE:** GitHub repository search reports a push within the last 90 days (cutoff: 2026-09-20 UTC), and the repository is not archived.
- **STALE:** no push within the last 90 days, and not archived.
- **ARCHIVED:** GitHub reports archived=true; this takes precedence over activity.

This is repository activity health, not application uptime, deployment health, security health, or runtime availability.

## Aggregate result

| Health status | Public repositories | Evidence |
|---|---:|---|
| ACTIVE | 89 | GitHub search: `user:TRTT-VOYAGE fork:false is:public pushed:>=2026-09-20` |
| STALE | 0 | GitHub search: `user:TRTT-VOYAGE fork:false is:public pushed:<2026-09-20` |
| ARCHIVED | 0 | GitHub search: `user:TRTT-VOYAGE fork:false is:public archived:true` |
| **TOTAL** | **89** | GitHub search: `user:TRTT-VOYAGE fork:false is:public` |

## Per-repository evidence

All 89 names below were returned by the public-only, non-fork search with the 90-day push filter. Therefore each row is classified ACTIVE for this snapshot. No private repository is listed.

| Public repository | Status |
|---|---|
| [TRTT-VOYAGE/ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | ACTIVE |
| [TRTT-VOYAGE/Affiliate-Offer-Truth-Verifier](https://github.com/TRTT-VOYAGE/Affiliate-Offer-Truth-Verifier) | ACTIVE |
| [TRTT-VOYAGE/AI-Hallucination-Fact-Check-Gatekeeper](https://github.com/TRTT-VOYAGE/AI-Hallucination-Fact-Check-Gatekeeper) | ACTIVE |
| [TRTT-VOYAGE/DR-DK-CORE-KERNEL](https://github.com/TRTT-VOYAGE/DR-DK-CORE-KERNEL) | ACTIVE |
| [TRTT-VOYAGE/DR-DK-MEMORY-VAULT](https://github.com/TRTT-VOYAGE/DR-DK-MEMORY-VAULT) | ACTIVE |
| [TRTT-VOYAGE/DR-DK-SAAS-NEW](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW) | ACTIVE |
| [TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | ACTIVE |
| [TRTT-VOYAGE/Immutable-Audit-Trail-Changelog-Vault](https://github.com/TRTT-VOYAGE/Immutable-Audit-Trail-Changelog-Vault) | ACTIVE |
| [TRTT-VOYAGE/Mobile-GitHub-Trigger-Console](https://github.com/TRTT-VOYAGE/Mobile-GitHub-Trigger-Console) | ACTIVE |
| [TRTT-VOYAGE/news-automation](https://github.com/TRTT-VOYAGE/news-automation) | ACTIVE |
| [TRTT-VOYAGE/potential-octo-computing-machine](https://github.com/TRTT-VOYAGE/potential-octo-computing-machine) | ACTIVE |
| [TRTT-VOYAGE/Privacy-Ownership-Controls](https://github.com/TRTT-VOYAGE/Privacy-Ownership-Controls) | ACTIVE |
| [TRTT-VOYAGE/Private-Algorithm-Free-Utility-Hub](https://github.com/TRTT-VOYAGE/Private-Algorithm-Free-Utility-Hub) | ACTIVE |
| [TRTT-VOYAGE/TheRules](https://github.com/TRTT-VOYAGE/TheRules) | ACTIVE |
| [TRTT-VOYAGE/THINKING-ROOM---TRTT-VOYAGE](https://github.com/TRTT-VOYAGE/THINKING-ROOM---TRTT-VOYAGE) | ACTIVE |
| [TRTT-VOYAGE/trtt-ai-model-framework](https://github.com/TRTT-VOYAGE/trtt-ai-model-framework) | ACTIVE |
| [TRTT-VOYAGE/trtt-ai-web-crawler-data-extractor](https://github.com/TRTT-VOYAGE/trtt-ai-web-crawler-data-extractor) | ACTIVE |
| [TRTT-VOYAGE/TRTT-AIOS-BLUEPRINT-ENGINE](https://github.com/TRTT-VOYAGE/TRTT-AIOS-BLUEPRINT-ENGINE) | ACTIVE |
| [TRTT-VOYAGE/TRTT-AIOS-FACTORY-CONTROL-PLANE](https://github.com/TRTT-VOYAGE/TRTT-AIOS-FACTORY-CONTROL-PLANE) | ACTIVE |
| [TRTT-VOYAGE/TRTT-AIOS-GITOPS-ENGINE](https://github.com/TRTT-VOYAGE/TRTT-AIOS-GITOPS-ENGINE) | ACTIVE |
| [TRTT-VOYAGE/TRTT-AIOS-QUALITY-GATES](https://github.com/TRTT-VOYAGE/TRTT-AIOS-QUALITY-GATES) | ACTIVE |
| [TRTT-VOYAGE/TRTT-AIOS-REPOSITORY-REGISTRY](https://github.com/TRTT-VOYAGE/TRTT-AIOS-REPOSITORY-REGISTRY) | ACTIVE |
| [TRTT-VOYAGE/TRTT-ASHEN-TOKEN-PROOF](https://github.com/TRTT-VOYAGE/TRTT-ASHEN-TOKEN-PROOF) | ACTIVE |
| [TRTT-VOYAGE/TRTT-BANGLADESH-PAYMENT-HUB](https://github.com/TRTT-VOYAGE/TRTT-BANGLADESH-PAYMENT-HUB) | ACTIVE |
| [TRTT-VOYAGE/trtt-blogger-publishing-automation](https://github.com/TRTT-VOYAGE/trtt-blogger-publishing-automation) | ACTIVE |
| [TRTT-VOYAGE/trtt-bootstrap-responsive-web-framework](https://github.com/TRTT-VOYAGE/trtt-bootstrap-responsive-web-framework) | ACTIVE |
| [TRTT-VOYAGE/TRTT-BUSINESS-OS](https://github.com/TRTT-VOYAGE/TRTT-BUSINESS-OS) | ACTIVE |
| [TRTT-VOYAGE/TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | ACTIVE |
| [TRTT-VOYAGE/TRTT-DEALS-HUB](https://github.com/TRTT-VOYAGE/TRTT-DEALS-HUB) | ACTIVE |
| [TRTT-VOYAGE/trtt-erp-crm-business-platform](https://github.com/TRTT-VOYAGE/trtt-erp-crm-business-platform) | ACTIVE |
| [TRTT-VOYAGE/TRTT-EvidenceLedger](https://github.com/TRTT-VOYAGE/TRTT-EvidenceLedger) | ACTIVE |
| [TRTT-VOYAGE/trtt-free-api-directory](https://github.com/TRTT-VOYAGE/trtt-free-api-directory) | ACTIVE |
| [TRTT-VOYAGE/trtt-free-programming-books-library](https://github.com/TRTT-VOYAGE/trtt-free-programming-books-library) | ACTIVE |
| [TRTT-VOYAGE/trtt-free-programming-learning-platform](https://github.com/TRTT-VOYAGE/trtt-free-programming-learning-platform) | ACTIVE |
| [TRTT-VOYAGE/trtt-github-gitops-pr-governance](https://github.com/TRTT-VOYAGE/trtt-github-gitops-pr-governance) | ACTIVE |
| [TRTT-VOYAGE/TRTT-GitHub-Studio](https://github.com/TRTT-VOYAGE/TRTT-GitHub-Studio) | ACTIVE |
| [TRTT-VOYAGE/trtt-gitops-evidence-ledger](https://github.com/TRTT-VOYAGE/trtt-gitops-evidence-ledger) | ACTIVE |
| [TRTT-VOYAGE/trtt-google-search-console-insights](https://github.com/TRTT-VOYAGE/trtt-google-search-console-insights) | ACTIVE |
| [TRTT-VOYAGE/trtt-headless-content-publishing-pipeline](https://github.com/TRTT-VOYAGE/trtt-headless-content-publishing-pipeline) | ACTIVE |
| [TRTT-VOYAGE/trtt-legacy](https://github.com/TRTT-VOYAGE/trtt-legacy) | ACTIVE |
| [TRTT-VOYAGE/trtt-local-ai-model-runner](https://github.com/TRTT-VOYAGE/trtt-local-ai-model-runner) | ACTIVE |
| [TRTT-VOYAGE/trtt-motherbox-survival](https://github.com/TRTT-VOYAGE/trtt-motherbox-survival) | ACTIVE |
| [TRTT-VOYAGE/trtt-nextjs-web-application-framework](https://github.com/TRTT-VOYAGE/trtt-nextjs-web-application-framework) | ACTIVE |
| [TRTT-VOYAGE/trtt-proofdesk](https://github.com/TRTT-VOYAGE/trtt-proofdesk) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Python-100](https://github.com/TRTT-VOYAGE/TRTT-Python-100) | ACTIVE |
| [TRTT-VOYAGE/trtt-python-django-backend-framework](https://github.com/TRTT-VOYAGE/trtt-python-django-backend-framework) | ACTIVE |
| [TRTT-VOYAGE/trtt-react-ui-component-library](https://github.com/TRTT-VOYAGE/trtt-react-ui-component-library) | ACTIVE |
| [TRTT-VOYAGE/trtt-schema-markup-generator](https://github.com/TRTT-VOYAGE/trtt-schema-markup-generator) | ACTIVE |
| [TRTT-VOYAGE/trtt-seo-technical-audit-engine](https://github.com/TRTT-VOYAGE/trtt-seo-technical-audit-engine) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Agent-Engine](https://github.com/TRTT-VOYAGE/TRTT-Spider-Agent-Engine) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-API-Directory](https://github.com/TRTT-VOYAGE/TRTT-Spider-API-Directory) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-DOM-Parser](https://github.com/TRTT-VOYAGE/TRTT-Spider-DOM-Parser) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-GitHub-Insights](https://github.com/TRTT-VOYAGE/TRTT-Spider-GitHub-Insights) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Graph-Engine](https://github.com/TRTT-VOYAGE/TRTT-Spider-Graph-Engine) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Knowledge-Library](https://github.com/TRTT-VOYAGE/TRTT-Spider-Knowledge-Library) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Project-Directory](https://github.com/TRTT-VOYAGE/TRTT-Spider-Project-Directory) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Repo-Standards](https://github.com/TRTT-VOYAGE/TRTT-Spider-Repo-Standards) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-SEO-Portal](https://github.com/TRTT-VOYAGE/TRTT-Spider-SEO-Portal) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Spider-Web-Framework](https://github.com/TRTT-VOYAGE/TRTT-Spider-Web-Framework) | ACTIVE |
| [TRTT-VOYAGE/trtt-tailwind-css-design-framework](https://github.com/TRTT-VOYAGE/trtt-tailwind-css-design-framework) | ACTIVE |
| [TRTT-VOYAGE/trtt-telegram-bot-miniapp-platform](https://github.com/TRTT-VOYAGE/trtt-telegram-bot-miniapp-platform) | ACTIVE |
| [TRTT-VOYAGE/trtt-text-to-diagram-flowchart-engine](https://github.com/TRTT-VOYAGE/trtt-text-to-diagram-flowchart-engine) | ACTIVE |
| [TRTT-VOYAGE/trtt-travel-affiliate-link-manager](https://github.com/TRTT-VOYAGE/trtt-travel-affiliate-link-manager) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-AFFILIATE-COMPASS](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-AFFILIATE-COMPASS) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-AGENT-WORK](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-AGENT-WORK) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-AMAZON](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-AMAZON) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-animated-computing-machine](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-animated-computing-machine) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-APPS](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-APPS) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-CRM](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-CRM) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-Decision-Evidence-Logs](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-Decision-Evidence-Logs) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-GIFT-STUDIO](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-GIFT-STUDIO) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING---TRTT-MAGIC-HTML](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING---TRTT-MAGIC-HTML) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-MEMORY-DIARY](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-MEMORY-DIARY) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION) | ACTIVE |
| [TRTT-VOYAGE/TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-SOFTWEAR](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-SOFTWEAR) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-Travelpayout](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-Travelpayout) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-urban-octo-lamp](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-urban-octo-lamp) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VOYAGE-WEBSITE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-WEBSITE) | ACTIVE |
| [TRTT-VOYAGE/TRTT-VoyageKit-](https://github.com/TRTT-VOYAGE/TRTT-VoyageKit-) | ACTIVE |
| [TRTT-VOYAGE/trtt-website-sitemap-robots-manager](https://github.com/TRTT-VOYAGE/trtt-website-sitemap-robots-manager) | ACTIVE |
| [TRTT-VOYAGE/TRTTcontributions](https://github.com/TRTT-VOYAGE/TRTTcontributions) | ACTIVE |
| [TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | ACTIVE |
| [TRTT-VOYAGE/TRTTVOYAGE](https://github.com/TRTT-VOYAGE/TRTTVOYAGE) | ACTIVE |
| [TRTT-VOYAGE/Zero-Trust-Secret-Backup-Guardian](https://github.com/TRTT-VOYAGE/Zero-Trust-Secret-Backup-Guardian) | ACTIVE |

## Evidence and limits

- The public-only query returned exactly **89** repositories.
- The active-within-90-days query returned exactly **89** repositories.
- The stale-before-cutoff query returned **0** repositories.
- The archived query returned **0** repositories.
- These are GitHub search results observed on 2026-12-19 UTC. Search indexing and query semantics are the evidence source; this report does not claim production service uptime.
- Private lane: excluded completely. Only the separate Owner-attested aggregate count of 15 may appear in public reconciliation documents.

**Result:** **89 ACTIVE · 0 STALE · 0 ARCHIVED — PUBLIC REPOSITORY ACTIVITY SNAPSHOT.**  
**Human Leads. AI Assists. GitHub Proves.**
