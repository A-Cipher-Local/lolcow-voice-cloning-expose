# Keem / Lolcow Infrastructure & Voice-Cloning Dossier

Sanitized, read-only research notes staged for public sharing. Unrelated case files, local databases, credentials, and personal records are intentionally excluded.

## Included Files
- `docs/voice_cloning_infrastructure_report.md` — Primary investigation write-up (updated baseline).
- `docs/technical_verification.md` — Live client-code verification of the voice-cloning surface (2026-12-26).
- `docs/claim_ledger.md` — Evidence-status ledger for non-technical claims, financial quotes, and DARVO allegations (2026-12-26).
- `docs/deep_dive_2026-12-26.md` — Deep-dive evidence log: external targets, subdomain/JS/client-key scans, transcript retries, and cross-references (2026-12-26; 2026-12-27 addendum on closure union, HF check, and live recheck).
- `docs/content_deep_dive_2026-12-27.md` — Content archive audit: event-log counts, TTS slices, stream-history reconciliation, transcript/media manifests, and Supabase count cross-checks (2026-12-27).
- `docs/lolcow_remediation_checklist.md` — Remediation notes.
- `docs/remediation_reconciliation.md` — Reconciles the root and dossier checklists; corrects the severity breakdown and the `[x]` vs Pending status conflict (2026-12-26).
- `docs/media_outreach_email.txt` — Draft outreach pitch.
- `docs/one_liner_summary.txt` — Short summary draft.
- `docs/reddit_post.txt` — Draft Reddit post.
- `docs/twitter_simple.txt` — Draft thread text.
- `docs/share_instructions.txt` — Sharing workflow and safe copy-paste framing.
- `docs/quick_facts.txt` — 10-point quick-facts draft.
- `docs/blog_post.txt` — Long-form blog draft.
- `docs/discord_format.txt` — Discord announcement draft.
- `docs/shareable_tweets.txt` — 10-tweet thread alternative.
- `exports/reconciliation_delta.json` — Exported reconciliation snapshot.
- `scripts/` — Local query, DNS audit, and chunk-fetch helper scripts.
- **Local query helper:** `scripts/query_lolcow.py` opens the local DB read-only and redacts known credential-shaped values (`ra=*** base64/JWT/API-key patterns) before printing; it does not write the DB.

## Claim Status

`docs/claim_ledger.md` is the authority for what the dossier proves, quotes without a source, alleges without documentation, or infers. The 2026-12-26 correction pass relabeled unsourced 50% quotes as unverified and the four DARVO incidents as alleged/not documented in every public draft. The report's financial-impact and conclusion language is labeled inference, and its revenue table is marked as a claim map rather than a financial disclosure. See the ledger's "Publication-artifact corrections" table. The 2026-12-27 content audit adds the event-log/TTS/stream-history/transcript reconciliation in `docs/content_deep_dive_2026-12-27.md`.

## Evidence & Scope Caveats
- **Excluded artifacts:** `./lolcow_osint.db` (referenced in several drafts with SHA-256 `faa58258007debbc98f7300476e8184c9775e04be371c9909f339674281dcdce`) is ignored by `.gitignore` and not included in this repository.
- **Count reconciliation:** Counts were checked against `scripts/supa_dump.txt` (158 corrected assets: 28 edge functions, 48 RPCs, 79 tables, 3 storage buckets; the 2026-12-15 snapshot was 157/47). The 2026-12-27 RPC correction removed one singular availability alias and added two confirmed RPCs. `voice_tts` holds 15 assets (5 edge functions, 3 RPCs, 6 tables, 1 bucket). The public drafts use the curated "8 voice-cloning endpoints" (5 edge functions + 3 RPCs), "6 tables + 1 bucket", and 3 host-source Discord RPC commands.
- **Unverified claims:** Revenue-split quotes, intent/DARVO interpretations, and the "50% while paying fewer humans" narrative remain draft commentary rather than audited proof. The technical endpoint/table/bucket inventory was verified against live client bundles on 2026-12-26; server-side edge-function behavior is not public.
- **Public footprint:** `A-Cipher-Local/lolcow-voice-cloning-expose` is public. As of 2026-12-27 it was synced to this corrected report, claim ledger, deep-dive log, and drafts; the older 13,711-byte snapshot with outdated counts and unsourced wording is no longer live. If using an older clone, replace it.
