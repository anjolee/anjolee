# Sourcing brief: Clarion, Forward Deployed Engineer (NYC, on-site)

Today is 2026-12-09.

Clarion builds AI agents that automate the healthcare patient journey (scheduling, referrals, refills). FDEs write production code (Node/TypeScript/React preferred), configure AI agents, own customer implementations end to end, and are the technical point of contact for customer teams. On-site NYC, ~10% travel. Base $150-200K + equity. Visa: transfers (H1B/OPT, O-1, TN) OK, no new sponsorship.

## Hard filters (a candidate failing ANY of these is OUT)
1. Located in NYC metro now (or clearly NYC-based in recent roles).
2. 3 to ~7 years of full-time experience post-undergrad (internships don't count). Under 3 = out. Over ~8 = out.
3. Has shipped production software directly with EXTERNAL customers (FDE, solutions/deployment/implementation engineer, founding engineer selling to customers, Palantir FDE/Deployment Strategist with real code). Customers who are only internal teams = out.
4. Clear signal of excellence: top CS/eng school (MIT, Stanford, CMU, Berkeley, Cornell, Columbia, Princeton, Harvard, Penn, Yale, Brown, Duke, Waterloo, UIUC, Georgia Tech, Michigan, UT Austin, Caltech, Dartmouth, NYU Courant/Tandon CS is borderline) OR strong engineering company (Palantir, Epic, big tech, Stripe, Ramp, Plaid, Databricks, OpenAI, Anthropic, Scale, Hebbia, Rogo, Harvey, Baseten, Modal, Vannevar, Retool, Sierra, Decagon, Tennr, Vooma, Abridge, other top VC-backed AI startups).
5. CS or equivalent technical degree.
6. Tenure: at least one full-time role held 12+ months. NO two-or-more back-to-back full-time stints under 12 months. Current role must be 6+ months old (HM rejects people who just started; started on or before ~June 2026).
7. NOT primarily a data scientist / data analyst / ML researcher, NOT frontend-only, NOT pure sales engineer who doesn't code, NOT Deloitte/Accenture/TCS/Infosys/Coforge consultancy-only.
8. LinkedIn timeline clean and verifiable (no confusing overlapping full-time jobs).

## Plus points
Healthcare/EHR experience (Epic, healthcare AI startups), Node/TS/React, project leadership owning customer deliverables, Palantir FDE, ex-founder.

## Reference profiles the HM likes
- Srujay K. (Berkeley CS, ex-McKinsey, high-growth startup) - now at Clarion
- Noah Nefsky (Waterloo CS, FDE at Tavily)
- Jonathan Schechter (Palantir FDE, NYC)

## How to research
Use mcp__Exa__web_search_exa with `category:people` queries (e.g. "category:people Forward Deployed Engineer Palantir New York Columbia"). Results include full LinkedIn timelines with dates and schools. Run many varied queries (8-15) to get breadth. Use mcp__Exa__web_fetch_exa on a linkedin.com/in URL if you need the full timeline for a promising person. Wiza (mcp__Wiza__search_prospects) can also find names but has no history; verify those via Exa. Do NOT use Clay (out of credits). Do not enrich emails.

Verify every hard filter from the actual dated timeline. Compute months for each full-time role. If you cannot verify a filter, mark it unverified and exclude unless otherwise outstanding.

Exclude these people (already the HM's references or at Clarion): Srujay K., Noah Nefsky, Jonathan Schechter. Exclude anyone currently at Clarion.

## Output
Write a JSON array to the file path you are given. Each element:
{
 "name": "", "linkedin": "https://linkedin.com/in/...", "location": "",
 "current_title": "", "current_company": "", "current_start": "YYYY-MM",
 "months_in_current": 0, "total_ft_years": 0,
 "school": "", "degree": "",
 "prior_roles": "Company (Title, YYYY-MM to YYYY-MM); ...",
 "customer_facing_evidence": "",
 "excellence_signal": "",
 "healthcare": true/false,
 "tenure_ok": true/false, "tenure_note": "",
 "tier": "S" | "A" | "B",
 "why": "one line",
 "risks": "one line"
}
Tier S = clears every hard filter with margin AND has 2+ strong signals (e.g. top school + Palantir/top startup, or FDE + healthcare). A = clears all filters, one strong signal. B = borderline. Only include people who pass all hard filters. Aim for 15-20 people. Quality over quantity: no fabrication; every fact must come from a profile you actually read.

Your final message: a short summary (count by tier, notable names) and the file path.
