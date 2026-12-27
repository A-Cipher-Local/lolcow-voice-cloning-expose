# Technical Verification: lolcow.co Voice-Cloning Surface

Date: 2026-12-26  
Scope: client-side JavaScript served from `https://www.lolcow.co/assets`, cross-checked against `scripts/supa_dump.txt` and `lolcow_osint.db`.  
Method: re-fetched the nine chunks named in the dump; all returned HTTP 200. This verifies what the client calls, not what the Supabase edge functions do internally.

## Evidence integrity

- `chunks_cache/` originally contained 60 files: 56 were 0-byte placeholders and only 4 had content. None of the 4 substantive files contained the voice-cloning strings. The cache was repaired the same day by re-fetching the missing assets: first the 56 placeholders, then the 17 chunks referenced by the dump but not yet cached. It now holds 78 files, 0 zero-byte, 4.10 MB, with 52/52 dump-referenced chunks present (the 2026-12-27 RPC correction added one chunk).
- The `source_chunk` names in `scripts/supa_dump.txt` and the database are accurate, but the local cache was not. Every row below was confirmed by a live re-fetch, not by the cached placeholder.
- The repaired cache is local only and is not committed to the dossier repository.

**Full-corpus scan:** all 78 cached chunks were scanned for `functions.invoke`, `.rpc`, `.from`, and `storage.from` calls. They reference 26 distinct edge-function names (6 `functions/v1/` paths + 20 `.invoke` calls) and 48 distinct RPC names across all subsystems. The dump's 28 edge functions exceed the 26 direct references because two are constructed/name-only (`merch-generate`, `tts-mint-token`); the 48 RPC names match the corrected dump exactly. Some edge functions are called via direct fetch with hardcoded URLs — for example, `admin-manage-manual-token` is called with POST to add a manual token and DELETE `?user_id=` to revoke one. That endpoint manages virtual Discord account-link tokens (exempting a user from re-authentication), not TTS overlay tokens. The voice-related subset matches the dump exactly; no additional voice-cloning endpoint or table names appear.

## Verified client-side surface

| Asset | Type | Client evidence | Status |
|---|---|---|---|
| `enqueue-voice-clone-job` | edge function | `useVoiceCloning.js` invokes it with `host_discord_id`, `vod_url`, `start_seconds`, `duration_seconds`, `consent_notes`, `extra_clips` | verified |
| `voice-clone-tts-test` | edge function | direct `POST /functions/v1/voice-clone-tts-test` with `voice_id`, `text`, `voice_settings_override`; Bearer JWT; project `dlmbqojnhjsecajxltzj.supabase.co` | verified |
| `enqueue-vod-audio-prep` | edge function | invoked with `youtube_video_id`; reads `vod_audio_prep_jobs` | verified |
| `tts-mint-token` | edge function | `ttsTokenService` invokes it with `{showId, role}` and returns `data.url`; writes `tts_overlay_tokens` | verified |
| `obs-trending-feed` | edge function | `OBSTrendingOverlay` invokes it with no body, expects `{headlines}`, refetches every 120 s | verified |
| `add_host_source_channel` | RPC | `useVoiceCloning.js` passes `p_host_discord_id`, `p_youtube_channel_id_text`, `p_channel_name`, `p_is_primary` | verified |
| `delete_host_source_channel` | RPC | passes `p_host_discord_id`, `p_youtube_channel_id` | verified |
| `set_host_source_channel_primary` | RPC | passes `p_host_discord_id`, `p_youtube_channel_id`, `p_is_primary` | verified |
| `recalculate_vod_revenue` | RPC | `AdminSuperChats` calls it with `target_video_id`; response includes `updated_events` and `total_usd` | verified |
| `host_voices` | table | selected/updated with `host_discord_id`, `elevenlabs_voice_id`, `elevenlabs_voice_name`, `source_vod_url`, `source_clip_duration_seconds`, `default_stability`, `default_similarity_boost`, `default_style`, `default_use_speaker_boost`, `is_active`, `settings` | verified |
| `voice_clone_jobs` | table | selected by id; job status flows to `result_voice_id` | verified (read path) |
| `vod_audio_prep_jobs` | table | selected with `youtube_video_id`, `status`, `storage_path`, `duration_seconds`, `transcript_status`, `suggested_clips`, `transcript_failure_reason` | verified |
| `host_source_channels` | table | selected with `youtube_channel_id`, `is_primary`, `notes`, joined to `youtube_channels` | verified |
| `tts_overlay_tokens` | table | written by the token service; list/revoke in admin UI | verified |
| `tts_show_config` | table | read/written by admin TTS show UI | verified |
| `vod-audio-cache` | storage bucket | `createSignedUrl(path, 3600)` default TTL | verified |
| `/admin/voice-cloning`, `/admin/voice-cloning/:discordId`, `/admin/tts`, `/admin/tts/shows/:showId`, `/tts-setup` | frontend routes | all `auth_guarded = 1` in `frontend_routes`; chunks reference the paths | verified |

**Completeness check:** the nine chunks contain exactly three `functions.invoke` calls (`enqueue-voice-clone-job`, `enqueue-vod-audio-prep`, `obs-trending-feed`) and four `.rpc` calls (`add_host_source_channel`, `delete_host_source_channel`, `set_host_source_channel_primary`, `recalculate_vod_revenue`). No additional voice-cloning endpoint names appear in the client surface.

## New findings from the admin UI

1. **The platform explicitly clones host voices with ElevenLabs Instant Voice Cloning.** `AdminVoiceCloning-BgQ-ATW8.js` says: "Admin-only tool for cloning host voices via ElevenLabs Instant Voice Cloning. Pick a host, map their YouTube channel(s), select a clean clip from a recent VOD, and generate a TTS-test sample. Consent must be obtained out-of-band per the ElevenLabs Voice Cloning Terms of Service."
2. **Host/self-service token issuance is Phase 2; admin minting is live.** `AdminTtsShow-sXAK19hc.js` says: "Tokens are minted via the `scripts/seed-test-show.ts` CLI in the lolcow-tts repo for Phase 1. Self-service token minting from this UI is planned for Phase 2." That page is list/revoke only. The separate `AdminTtsUrls-Bgy6ZwMu.js` ("Dock & OBS URLs") says: "Each click mints a new token (old links keep working until revoked on the per-show Tokens tab)." So admins can mint on demand today; the Phase 1 CLI note refers to host/self-service issuance. The UI names a separate `lolcow-tts` repository but exposes no URL for it.
3. **`recalculate_vod_revenue` is a SuperChat revenue operation**, not a voice-cloning operation; it returns `updated_events` and `total_usd`.
4. **`obs-trending-feed` is a 120-second polling endpoint** for the OBS overlay.
5. **There is a consent affirmation flow, but the host does not sign in the UI.** `AdminVoiceCloningHost-BxPXTdoH.js` has a "Confirm consent before cloning" modal: it states that ElevenLabs ToS require explicit consent, shows the host, clip timestamps/durations, total duration, and source URL, provides an optional notes field (max 1,000 characters, placeholder "signed agreement on file, dated 2026-05-03"), and requires a checkbox: "I affirm consent has been obtained from this host per the ElevenLabs Voice Cloning Terms of Service." It records the affirming admin's email and timestamp, submits `consent_notes`, and receives a `consent_log_id`; the job status page displays "Consent log: {id}". The system therefore logs an admin attestation, not a host-signed document.
6. **One token-admin path is broken client-side.** The DELETE branch of `admin-manage-manual-token` builds `undefined/functions/v1/admin-manage-manual-token?user_id=...`, so revocation would target an invalid host. This is the separate Discord account-link token system, not TTS. It matches remediation checklist Finding #1.

## What this does not establish

- No server-side edge-function code was available. Authorization, rate limits, and whether a queued job actually reaches ElevenLabs cannot be verified from the client.
- No public URL for the `lolcow-tts` repository; the UI names it but does not link it.
- No evidence of actual cloned voices in broadcasts. This is client-visible capability and administration, not proof of use.
- The consent log records an admin's affirmation, optional notes, and a timestamp; it is not a host-signed agreement and does not attach a consent document.
- Revenue-share quotes, intent/DARVO interpretations, and the "50% while paying fewer humans" narrative remain separate commentary and are not established by this technical surface.
- The cache initially contained 56 zero-byte placeholders; that has been repaired, but any earlier analysis that relied only on those filenames remains weaker than a live re-fetch.

## Manifest integrity and external assets

- All 158 rows in the corrected `scripts/supa_dump.txt` have their asset name present in the cited chunk (158/158); the original 2026-12-15 snapshot had 157/157.
- The consent log table/schema is not in the 158-asset corrected dump (or the 157-asset original snapshot); only the client's `consent_log_id` reference and returned ID are visible.
- The cited Hugging Face model dump exists: the API returns HTTP 200 for `CappyAdams/lolcow-rvc-model-dump`, pipeline `audio-to-audio`, tags `lolcow`/`youtube`/`rvc`, 10 files including `.pth`/`.index` pairs for ElamDoesTiktok, NovaOnline, and Pouboy, last modified 2026-09-12, 0 downloads. The README contains the quoted purpose and the community-section takedown offer. This verifies the asset's existence and wording, not how it was used.

## Fetched chunks

| File | Size | SHA-256 |
|---|---:|---|
| `useVoiceCloning.js` | 13,950 | `0795504585c4f58084b407fecaaa40429321e9c9e641b791622a112e87f09d53` |
| `AdminVoiceCloning-BgQ-ATW8.js` | 5,714 | `9182c89f3bc535e4dc88696bf63801e7f519e3db1acc0a8e8c381dc72d278bce` |
| `AdminVoiceCloningHost-BxPXTdoH.js` | 105,667 | `0e7216352d296147793bd6ebff21a0e6da15c0838dae10d01dc1c40c573e667d` |
| `AdminTtsShow-sXAK19hc.js` | 5,478 | `d1292ac2749910a0c7b32532723c7628d98bdbe61dba054ef0b2f1f52743f3fc` |
| `ttsTokenService-BoS_lLnI.js` | 666 | `499cb7fe45156c99972698435e84524634d467d1cae5a5bd9c3101aee115ff49` |
| `OBSTrendingOverlay--bbaLbRD.js` | 1,609 | `339323b0c655eb3237299bf7cb661b54f4c9e7b6ef78ce40b3017cb77d37eeb5` |
| `AdminSuperChats-D_Uhd86X.js` | 125,498 | `c1277e021f08cf524b25fcce06274255c5740f91764f85715b5baf5a711fc5a5` |
| `AdminTtsUrls-Bgy6ZwMu.js` | 2,389 | `5a80423bc48449a2c3f4b79d8f9baac90f6306b67649b507036a1195f4315a40` |
| `TtsSetup-D4lYjrDS.js` | 11,350 | `6b944f41d93e09bb70da37cd6e0bb9acb78b3e16cefb912a429db8adb46ab514` |

Note: the local cache stores `useVoiceCloning.js` without the `-Bx9LFoG2` suffix; the live URL is `useVoiceCloning-Bx9LFoG2.js`.