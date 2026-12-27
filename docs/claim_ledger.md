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
| 2 | 8 voice-cloning endpoints (5 edge functions + 3 RPCs), 6 tables + 1 bucket, 5 admin routes | Report §1–§5; one-liner; drafts | `supa_dump.txt`; 78 cached chunks; `frontend_routes` | Verified | Server-side schema/edge listing |
| 3 | 158 corrected client assets across 7 subsystems (28 edge functions, 48 RPCs, 79 tables, 3 buckets); the 2026-12-15 DB snapshot was 157/47 | Report methodology; correction log | `supa_dump.txt`; 158/158 corrected names present in cited chunks; 157/157 original snapshot | Verified as a client-derived inventory, not a full schema | Full Supabase schema export; server-only tables may be missing (e.g., consent log) |
| 4 | `lolcow_osint.db` is 360,448 bytes with SHA-256 `faa58258…7dcdce` | Report methodology; README | `sha256sum` and `stat` on the local DB | Verified | None; snapshot hash and size match |
| 5 | `CappyAdams/lolcow-rvc-model-dump` exists; README purpose and takedown offer | Report HF section | Hugging Face API (HTTP 200; 10 files; audio-to-audio; tags) and raw README | Verified externally | Usage evidence; the dump's existence is not evidence of use |
| 6 | Clone-job submission returns a `consent_log_id`; job page displays it | Report §1 note; verification record | `AdminVoiceCloningHost` modal and job-status code | Verified client-side | Consent-log table/schema and retention rules |
| 7 | Admin token minting is live; host/self-service minting is Phase 2 via a `lolcow-tts` CLI | Verification record | `AdminTtsShow` and `AdminTtsUrls` UI strings | Verified UI text; repo not public | Public `lolcow-tts` repo or server-side token flow |
| 8 | `admin-manage-manual-token` manages Discord account-link tokens; its DELETE branch is broken | Verification record; remediation Finding #1 | `AdminUsers` direct-fetch code (`undefined/...` in DELETE) | Verified client-side | Server-side behavior; fix the URL template |

## Financial claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 9 | Keemstar gets 50% of the show (community quote; report now notes no links or dates archived) | Key financial points | Quote only; no thread URLs, dates, or archives | Unsourced | Archived thread links with dates, or payment/stream revenue records |
| 10 | Richard's marriage is sacrificed for ad revenue, split between Keem's 50% and a two-way cut | Key financial points | Quote only | Unsourced | Same; ideally on-record interviews or filings |
| 11 | Keem monetizes Wings of Redemption's divorce | Key financial points | Quote only | Unsourced | Same; avoid conflating public divorce filing with monetization intent |
| 12 | Lolcow live launched intending DSP, Wings, and Boogie to profit from their hate | Key financial points | Assertion, no citation | Unsourced/interpretive | Contemporary announcements, interviews, or internal records |
| 13 | "The show has turned into a plea for money to perform silly stunts" | Key financial points | Quote only | Unsourced | Archived thread/interview with context |
| 14 | "One of their primary publicity sources (which they benefited from) was removed" | Key financial points | Vague assertion; no source identified | Unsourced | Identify the source, date, and removal action |
| 15 | Voice cloning reduces host payouts, maintains the 50% split, preserves content continuity, and eliminates host leverage | "Voice Cloning Financial Impact" | Causal inference from the existence of the tool | Inference | Payout data, host contracts, headcount/timing, and platform records |
| 16 | The platform maintains a 50% split "while paying fewer humans" | One-liner (rewritten) and report revenue table | The one-liner now labels the split/payout claim unverified; the report table is a claim map, not a disclosure | Unsourced/inferential | Payout and headcount data over time |

## DARVO and incident claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 17 | DARVO = Deny, Attack, Reverse Victim/Offender; voice cloning could enable each stage | DARVO section | Conceptual framework plus speculative mapping | Conceptual | None for the definition; the application claims need separate evidence |
| 18 | Lynx / former employee (April 2025): denied flirtatious calls, attacked her stability, reversed as "abusive" | Alleged incidents list (report now says "not documented in this dossier") | Allegation only; no posts, records, or reporting | Alleged, undocumented | Contemporaneous posts, messages, filings, reporting, or on-record statements |
| 19 | Brantley (fiancée): denied knowledge, attacked critics, reversed as "witch hunt victim" | Same | Allegation only | Alleged, undocumented | Same |
| 20 | Sweet Tea (LCU host): denied awareness, attacked credibility, reversed as "unfair targeting" | Same | Allegation only | Alleged, undocumented | Same |
| 21 | 1buffweeb / ex-employee: denied firing, attacked as "disgruntled", reversed as "ingratitude" | Same | Allegation only | Alleged, undocumented | Same |
| 22 | The incidents were presented as "Documented" (earlier report wording) | Report heading and wording | No documents are present in the dossier | Resolved for wording — report now reads "Alleged ... (not documented in this dossier)"; the incidents themselves remain undocumented | Independent posts, records, filings, reporting, or on-record statements; wording changes do not make the allegations true |

## Motive and conclusion claims

| # | Claim | Location | Evidence in dossier | Status | What would settle it |
|---|---|---|---|---|---|
| 23 | Motives are financial, operational, power/control, and cultural | Conclusion (rewritten) | Inference from the tool's existence and platform context | Inference | Evidence of decisions, incentives, and communications; avoid asserting intent |
| 24 | Voice cloning is "a strategic component of the Keemstar/lolcow live financial and power ecosystem" | Conclusion (rewritten) | The conclusion now labels deliberate strategic intent as an inference, not a finding | Inference | Same as #23; the word "strategic" implies intent |
| 25 | Next step: report ElevenLabs ToS violations | Next steps | No ToS analysis or specific conduct mapped in the dossier | Unverified | Review the current ElevenLabs voice-cloning terms and map specific conduct to them |
| 26 | The marriage to Brantley was fake for tax purposes / a tax scam | Prior research claims; not in the current report | No direct evidence; a 2018 tax-fraud case involved a different James Brantley and is unrelated | Unsupported | Marriage/tax records, filings, or on-record evidence; do not publish without them |
| 27 | "Somebody Vs Nobody" (2026-09-01) as a 1buffweeb video | Prior session notes / 1buffweeb section | YouTube search returned a different Stank Tank episode (`g2mt57NqDsc`), not that title/date | Unverified | Exact title, channel, upload date, or URL |

## Content archive observations (supporting evidence, not publication claims)

| # | Observation | Evidence | Status | What would settle it |
|---|---|---|---|---|
| 28 | lolcowlive 17,447 event rows / 149 distinct log IDs / 150 archive log files; wings 62,216 / 671 / 672; TTS slices 89/$1,349.81 and 46/$117.79 | Parsed event and TTS TSVs | Verified parsed archive aggregates; audience-generated chat/donation, not receipts | A verified TTS/donation export or platform revenue report |
| 29 | `e3b0c44298fc1c14` is the SHA-256 of the empty string and an aggregate/system bucket, not a donor; top real lolcowlive hash `6192b33548e74740` $5,430.00; top wings hash `b71b1c6ff5f90eef` $4,549.93 | Parsed event TSVs | Verified as an archive artifact; hashes are pseudonymous, not names | Platform donor/payment records |
| 30 | lolcowlive event/stream/empty-end sums all $118,101.59; wings event $91,027.78 vs stream $90,989.47 (gap $38.31) and empty aggregate $90,839.63 (gap $188.15); 2024-11-11 51h38m outlier; correlation parser changes n/r values | Parsed TSVs + `analyze_correlations.py` | Verified parsed data; wings gap and 51h row unresolved | Raw stream/export reconciliation and source logs |
| 31 | 7/13 transcripts with text VTTs; 4 HTTP 429 IDs storyboard/image-only under `android,ios` (`sb0`-`sb3`, no video/audio) and DRM on web retries; 2 age-gated IDs; no text VTT | yt-dlp logs, `--list-formats`, `.info.json`, `.en.vtt` | Verified direct file/log check; not proof the videos contain no captions | Platform caption/accessibility records or on-platform transcript access |
| 32 | Media manifest 17 rows (13 `ytsearch` with metadata / 4 `bing_media` blank owner/title); Supabase counts 79 rows, 26 nonzero/53 zero, voice/job tables 0 visible | `media_manifest.tsv`, `supabase_table_counts.tsv`, REST probes | Verified metadata-only; zero under anon/RLS is not proof of empty server tables | Server-side schema/export and authenticated row counts |

## Status of recommended edits

- Applied: the report now reads "**Alleged Keemstar DARVO Incidents (not documented in this dossier):**" and the 50% quote is marked as a community quote with no archived links or dates.
- Applied: the report's revenue-split table is marked as a claim map, and the financial-impact and conclusion language is labeled inference.
- Applied: public drafts were corrected to stop calling the incidents "Documented" and the 50% quote "Confirmed." See "Publication-artifact corrections" below.
- Open: rows 18–21 remain serious allegations requiring independent sourcing and legal review. Wording changes do not make them true.

## Publication-artifact corrections

| File | Issue | Status |
|---|---|---|
| `reddit_post.txt` (keem: `docs/reddit_post.txt`) | Used "Confirmed:" for an unsourced quote and "Documented" for allegations | Corrected to "Unverified community quotes" and "Alleged ... not documented in this dossier" |
| `twitter_simple.txt` (keem: `docs/twitter_simple.txt`) | Same unsourced "Documented" wording and a "proves" implication | Corrected; DARVO labeled conceptual, audio described as a fabrication risk |
| `media_outreach_email.txt` (keem: `docs/media_outreach_email.txt`) | Same "Documented"/"Confirmed" issues; strategic-infrastructure framing asserted intent | Corrected; possible effects labeled as not proven |
| `one_liner_summary.txt` (keem: `docs/one_liner_summary.txt`) | Asserted the 50% split and DARVO escalation as fact | Rewritten to separate verified client-side inventory from unverified claims |
| `blog_post.txt` (root) | Wrong counts (7 tables, 4 Discord commands, 8 edge functions) and unsourced "Multiple Reddit threads confirm" | Corrected to 5 edge + 3 RPC, 6 tables + 1 bucket, 3 Discord commands; unsourced quotes relabeled |
| `quick_facts.txt` (root) | Same count errors; "confirmed by hosts" unsupported | Corrected counts and status; notes local DB is not in the public repo |
| `share_instructions.txt` (root; keem: `docs/share_instructions.txt`) | Quick-copy line repeated "Documented"; stale repo/file list and wrong counts | Corrected; copy now warns that incidents are undocumented and lists actual repo files |
| `discord_format.txt` (root; keem: `docs/discord_format.txt`) | Stale counts (8 edge functions, 7 tables), "confirmed" 50% quote, and "Documented" incidents | Corrected to 5+3 endpoints, 6 tables + 1 bucket, 5 admin routes; financial/incident claims labeled unverified/alleged |
| `shareable_tweets.txt` (root; keem: `docs/shareable_tweets.txt`) | Stale counts, "Multiple Reddit threads confirm," "Documented across," and unsupported causal/motive claims | Corrected counts; claims labeled unverified/alleged/inference; causation and motive language removed or qualified |

Do not publish rows 18–21 as fact; they are serious allegations requiring independent sourcing and legal review.