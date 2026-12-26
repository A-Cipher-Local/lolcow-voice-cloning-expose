# Claim Ledger: lolcow.co Voice-Cloning Dossier

Date: 2026-12-26  
Scope: every non-technical claim in `docs/voice_cloning_infrastructure_report.md` and the public drafts, with the evidence actually present in this dossier.

**This ledger does not adjudicate truth.** It records what the dossier proves, what it quotes without a source, and what it infers. Several entries are serious allegations about real people. They should not be published as fact without reporting, records, or on-documentation review and legal consideration.

Status key:
- **Verified** — confirmed by client code, admin UI, database content, or an external API/README.
- **Unsourced** — asserted or quoted in the dossier with no link, date, archive, or document.
- **Alleged, undocumented** — a serious accusation with no supporting material in the dossier.
- **Inference** — a causal or motivational conclusion drawn from infrastructure, not evidence of intent or effect.
- **Conceptual** — a framework or definition, not a factual claim.

## Technical and methodological claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 1 | lolcow.co uses ElevenLabs to clone host voices | Exec summary; voice section | Admin UI copy; client calls to `enqueue-voice-clone-job` and `voice-clone-tts-test` | Verified client-side | Server-side edge code showing ElevenLabs execution |
| 2 | 8 voice-cloning endpoints (5 edge functions + 3 RPCs), 6 tables + 1 bucket, 5 admin routes | Report §1–§5; one-liner; drafts | `supa_dump.txt`; 77 cached chunks; `frontend_routes` | Verified | Server-side schema/edge listing |
| 3 | 157 assets across 7 subsystems | Report methodology; conclusion | `supa_dump.txt`; 157/157 names present in cited chunks | Verified as a client-derived inventory, not a full schema | Full Supabase schema export; server-only tables may be missing (e.g., consent log) |
| 4 | `lolcow_osint.db` is 360,448 bytes with SHA-256 `faa58258…7dcdce` | Report methodology; README | `sha256sum` and `stat` on the local DB | Verified | None; snapshot hash and size match |
| 5 | `CappyAdams/lolcow-rvc-model-dump` exists; README purpose and takedown offer | Report HF section | Hugging Face API (HTTP 200; 10 files; audio-to-audio; tags) and raw README | Verified externally | Usage evidence; the dump's existence is not evidence of use |
| 6 | Clone-job submission returns a `consent_log_id`; job page displays it | Report §1 note; verification record | `AdminVoiceCloningHost` modal and job-status code | Verified client-side | Consent-log table/schema and retention rules |
| 7 | Admin token minting is live; host/self-service minting is Phase 2 via a `lolcow-tts` CLI | Verification record | `AdminTtsShow` and `AdminTtsUrls` UI strings | Verified UI text; repo not public | Public `lolcow-tts` repo or server-side token flow |
| 8 | `admin-manage-manual-token` manages Discord account-link tokens; its DELETE branch is broken | Verification record; remediation Finding #1 | `AdminUsers` direct-fetch code (`undefined/...` in DELETE) | Verified client-side | Server-side behavior; fix the URL template |

## Financial claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 9 | Keemstar gets 50% of the show ("confirmed across multiple Reddit threads") | Key financial points | Quote only; no thread URLs, dates, or archives | Unsourced | Archived thread links with dates, or payment/stream revenue records |
| 10 | Richard's marriage is sacrificed for ad revenue, split between Keem's 50% and a two-way cut | Key financial points | Quote only | Unsourced | Same; ideally on-record interviews or filings |
| 11 | Keem monetizes Wings of Redemption's divorce | Key financial points | Quote only | Unsourced | Same; avoid conflating public divorce filing with monetization intent |
| 12 | Lolcow live launched intending DSP, Wings, and Boogie to profit from their hate | Key financial points | Assertion, no citation | Unsourced/interpretive | Contemporary announcements, interviews, or internal records |
| 13 | "The show has turned into a plea for money to perform silly stunts" | Key financial points | Quote only | Unsourced | Archived thread/interview with context |
| 14 | "One of their primary publicity sources (which they benefited from) was removed" | Key financial points | Vague assertion; no source identified | Unsourced | Identify the source, date, and removal action |
| 15 | Voice cloning reduces host payouts, maintains the 50% split, preserves content continuity, and eliminates host leverage | "Voice Cloning Financial Impact" | Causal inference from the existence of the tool | Inference | Payout data, host contracts, headcount/timing, and platform records |
| 16 | The platform maintains a 50% split "while paying fewer humans" | One-liner; exec summary | Combines unsourced 50% claim with unmeasured headcount change | Unsourced/inferential | Payout and headcount data over time |

## DARVO and incident claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 17 | DARVO = Deny, Attack, Reverse Victim/Offender; voice cloning could enable each stage | DARVO section | Conceptual framework plus speculative mapping | Conceptual | None for the definition; the application claims need separate evidence |
| 18 | Lynx / former employee (April 2025): denied flirtatious calls, attacked her stability, reversed as "abusive" | "Documented" incidents list | Allegation only; no posts, records, or reporting | Alleged, undocumented | Contemporaneous posts, messages, filings, reporting, or on-record statements |
| 19 | Brantley (fiancée): denied knowledge, attacked critics, reversed as "witch hunt victim" | Same | Allegation only | Alleged, undocumented | Same |
| 20 | Sweet Tea (LCU host): denied awareness, attacked credibility, reversed as "unfair targeting" | Same | Allegation only | Alleged, undocumented | Same |
| 21 | 1buffweeb / ex-employee: denied firing, attacked as "disgruntled", reversed as "ingratitude" | Same | Allegation only | Alleged, undocumented | Same |
| 22 | The incidents are "Documented" | Report heading and wording | No documents are present in the dossier | Misleading | Change to "alleged/unverified" unless documents are added |

## Motive and conclusion claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 23 | Motives are financial, operational, power/control, and cultural | Conclusion | Inference from the tool's existence and platform context | Inference | Evidence of decisions, incentives, and communications; avoid asserting intent |
| 24 | Voice cloning is "a strategic component of the Keemstar/lolcow live financial and power ecosystem" | Conclusion | Interpretive synthesis | Inference | Same as #23; the word "strategic" implies intent |
| 25 | Next step: report ElevenLabs ToS violations | Next steps | No ToS analysis or specific conduct mapped in the dossier | Unverified | Review the current ElevenLabs voice-cloning terms and map specific conduct to them |
| 26 | The marriage to Brantley was fake for tax purposes / a tax scam | Prior research claims; not in the current report | No direct evidence; a 2018 tax-fraud case involved a different James Brantley and is unrelated | Unsupported | Marriage/tax records, filings, or on-record evidence; do not publish without them |
| 27 | "Somebody Vs Nobody" (2026-09-01) as a 1buffweeb video | Prior session notes / 1buffweeb section | YouTube search returned a different Stank Tank episode (`g2mt57NqDsc`), not that title/date | Unverified | Exact title, channel, upload date, or URL |

## Recommended edits

- Change "**Documented Keemstar DARVO Incidents:**" to "**Alleged Keemstar DARVO Incidents (not documented in this dossier):**".
- Change "(confirmed across multiple Reddit threads)" to "(quoted from community threads; no links or dates archived in this dossier)".
- Keep the financial-impact and motive language labeled as inference wherever it appears.
- Do not publish rows 18–21 as fact; they are serious allegations requiring independent sourcing and legal review.