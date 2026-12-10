# Sourcing brief v2: Varick Agents, Senior FDE (SF). Optimise for HIREABLE + MOVABLE + IN-BUDGET

Today is 2026-12-09. First read the original brief at /home/user/anjolee/sourcing/varick/brief.md (role, hard filters, output schema). Everything there still applies. This v2 adds the hiring manager's (HM) latest rejection feedback and three extra lenses. Where they conflict, v2 wins.

## HM feedback from 28 rejections (read carefully)
- Pedigree is the #1 filter: top-30 school OR standout signal (technical founder, early at a top AI startup, FDE at Palantir/Scale-tier). Most rejections were missing this.
- Builder + client-facing HYBRID. Pure SWE, pure data science and pure PM/TPM profiles get passed REGARDLESS of AI depth. A PM title is OK only with clear hands-on build evidence (code, shipped agents, Python).
- Dealbreaker: a polished executive communicator who can hold the room with Fortune 500 C-suite. Look for client/exec-facing evidence: consulting, FDE, deployment, founder selling to enterprises, speaking.
- Interview loop includes a consulting-style case with the Head of FDE, so ex-consulting/banking + now building is a plus.
- HM target companies: Palantir, Scale AI, Snowflake, OpenAI, Anthropic, Datadog, Decagon, Sierra, McKinsey, BCG X. Avoid Deloitte and Accenture.
- US citizen / green card only (several solid profiles were passed over for this). Prefer US education + US career; flag anything unclear.
- Must truly commit to SF on-site 5 days + 20-40% travel.

## New lenses (score each 1-3 and include in output)
1. **comp_fit**: base likely within $175-250K. 3 = mid-level IC, 3-8 yrs, at startups/consulting/mid-band. 2 = senior IC or big-tech L5-ish. 1 = Staff+/Principal/exec/VP, or current OpenAI/Anthropic. EXCLUDE score 1. DO NOT include anyone currently at Anthropic or with Anthropic in their history (recruiter instruction).
2. **move_likelihood**: 3 = 12-36 months in current role (past the cliff, not freshly promoted), or company stalled/acquired/shrinking. 2 = 36-60 months, or 9-12 months. 1 = under 9 months, sitting founder, just promoted, or 5+ yrs at a rocket-ship with big equity. EXCLUDE score 1 unless otherwise exceptional.
3. **sf_now**: 3 = profile location SF Bay AND current role SF-based. 2 = SF Bay profile, role location unstated. EXCLUDE anyone not in SF Bay now.

Add these fields to each JSON object: "comp_fit", "move_likelihood", "sf_now" (ints), "exec_comm_evidence" (string), "hands_on_build_evidence" (string).

## Exclusions
Skip everyone in /home/user/anjolee/sourcing/varick/exclude.txt (already evaluated). Run 15+ varied Exa category:people searches. Read each profile's dated timeline before including. No fabrication. Aim for 10-12 people who pass everything. Quality over count: return fewer rather than pad.
