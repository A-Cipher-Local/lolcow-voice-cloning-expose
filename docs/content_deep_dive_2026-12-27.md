# Content Deep Dive — lolcowlive / wings archives (2026-12-27)

Separate keem/lolcow working note. This is an archive-content audit, not a
publication and not a finding about internal operations, consent, or revenue
arrangements.

## 1. Scope and method

- Sources: the parsed event and stream-history TSVs from the public
  `wingsofsuperchats/lolcowlive` and `wingsofsuperchats/wings` archives, plus
  the transcript/media manifests and the Supabase table-count probe. The raw
  JS chunks and the local `lolcow_osint.db` are not used here; the DB remains
  excluded from shareable material.
- Parsed inputs:
  - `lolcowlive_events.tsv` — 17,447 data rows
  - `wings_events.tsv` — 62,216 data rows
  - `lolcowlive_stream_history.tsv` — 145 data rows
  - `wings_stream_history.tsv` — 671 data rows
  - `lolcowlive_tts_events.tsv` — 89 rows
  - `wings_tts_events.tsv` — 46 rows
  - `transcripts_status.tsv` — 13 rows
  - `media_manifest.tsv` — 17 rows
  - `supabase_table_counts.tsv` — 79 rows
- Method: count event types, group by `log`, sum `usd`, keyword-slice the
  event text, aggregate by date/month, parse VTT cue blocks, inspect
  `automatic_captions` keys, and tabulate REST status/counts. Author IDs are
  already hashed in the TSVs. No new requests were made and no credentials
  were used.
- Status language: "observed" means a direct check of the local parsed file;
  "parsed aggregate" means sums/counts over those rows; "audience-generated"
  means the rows are chat/donation text, not receipts or official statements.

## 2. Event-log inventory

| Archive | Event rows | Distinct `log` IDs | Files in `logs/` | Date range | Superchat rows | Superchat USD | TTS rows | TTS USD |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| lolcowlive | 17,447 | 149 | 150 | 2024-02-06 → 2024-12-15 | 7,550 | $118,101.59 | 89 | $1,349.81 |
| wings | 62,216 | 671 | 672 | 2023-01-14 → 2024-12-15 | 12,185 | $91,027.78 | 46 | $117.79 |

The archive has 150/672 files in `logs/` (including `.gitkeep`), while the
parsed TSVs carry 149/671 distinct `log` IDs. The extra file in each archive
is the `logs/.gitkeep`; one file per archive is not an event-bearing log. The
row totals above are the parsed event counts, not a claim that every file in
`logs/` contributes events.

Event types:

| Event | lolcowlive | wings |
|---|---:|---:|
| `superchat` | 7,550 | 12,185 |
| `viewcount` | 6,777 | 24,962 |
| `ban` | 2,717 | 23,153 |
| `start` | 149 | 671 |
| `end` | 149 | 669 |
| `wings_message` | 105 | 576 |
| **Total** | **17,447** | **62,216** |

The lolcowlive start/end counts are equal (149/149); wings has 671 starts and
669 ends, consistent with 671 stream rows and two unclosed/missing end logs.

## 3. The empty-hash aggregate bucket

`e3b0c44298fc1c14` is the SHA-256 of the empty string. In both event TSVs it
is an aggregate/system bucket, not a donor:

| Archive | Empty-hash rows | By event | USD |
|---|---:|---|---:|
| lolcowlive | 6,991 | 6,777 viewcount, 149 end, 65 start | $118,101.59 |
| wings | 26,139 | 24,962 viewcount, 669 end, 506 start, 2 superchat | $90,839.63 |

For lolcowlive, the empty-hash USD is the stream-end total on the 149 `end`
rows; it is not 6,991 separate donations. For wings, the empty hash carries
$90,824.63 on the 669 `end` rows plus $15.00 on two `superchat` rows.

Excluding that bucket, the top lolcowlive superchat donors by summed USD are:

| Author hash | Superchat USD |
|---|---:|
| `6192b33548e74740` | $5,430.00 |
| `c736ac3a313abf69` | $4,080.36 |
| `e783ed1670224cef` | $3,456.53 |
| `f5828ef172d62c9e` | $2,551.70 |
| `7586c78299c365bd` | $2,051.45 |

The top wings donors are:

| Author hash | Superchat USD |
|---|---:|
| `b71b1c6ff5f90eef` | $4,549.93 |
| `98ac9b28bedb6ee5` | $3,309.00 |
| `af78becaac539cb0` | $2,428.67 |
| `0cc57f05bf8d8bb6` | $2,189.93 |
| `fccd526ffdf5b871` | $1,920.00 |

These are pseudonymous IDs, not names. Any ranking that places `e3b0c44298fc1c14`
first is an artifact of the empty-string hash and the stream-end aggregate.

### Reconciliation

| Measure | lolcowlive | wings |
|---|---:|---:|
| Event `superchat` rows sum | $118,101.59 | $91,027.78 |
| Stream-history `superchats` sum | $118,101.59 | $90,989.47 |
| Empty-hash `end` USD | $118,101.59 | $90,824.63 |
| Empty hash + two superchat rows | $118,101.59 | $90,839.63 |
| Event minus stream history | $0.00 | +$38.31 |
| Event minus empty aggregate | $0.00 | +$188.15 |

lolcowlive reconciles exactly across all three views. Wings has an unresolved
$38.31 gap between the event slice and the stream-history table, and an
$188.15 gap between the event slice and the empty aggregate (including its two
$15 superchat rows). The gap could be omitted/duplicated rows, rounding, or a
different aggregation boundary; the parsed files alone do not settle which.
Do not describe wings as an exact match.

## 4. TTS-related event slices

| Archive | TTS rows | `superchat` | `ban` | `start` | `wings_message` | USD |
|---|---:|---:|---:|---:|---:|---:|
| lolcowlive | 89 | 78 | 7 | 2 | 2 | $1,349.81 |
| wings | 46 | 16 | 30 | 0 | 0 | $117.79 |

These are keyword slices, not a verified TTS log. The lolcowlive slice has 35
rows mentioning "tts", 19 mentioning "clone", and 29 mentioning "voice"
(with overlaps); 2 mention "heart" and 1 "black_heart" (idiom/emoji, not TTS).
The wings slice has 6 TTS mentions and 1 clone mention. All 89/46 keys are
present in the main event TSVs.

Top lolcowlive items:

- 2024-09-27 — $49.99 — "Dan I begged you to put together a better stream
  than this… Make the text to speech amount lower."
- 2024-09-28 — $99.99 — "*dj Khalid voice* another one"
- 2024-10-30 — $100.00 — "Wings clone"

"Wings Clone" appears 17 times, all on 2024-10-30, totaling $272.39. The top
is the $100.00 donation; other texts mention a poll/game win, replacing Wings
full time, cosplay, and scarecrows. This reads as an audience joke/referendum
cluster, not evidence of a hosted clone feature. The other two clone mentions
are separate.

lolcowlive monthly TTS slice:

| Month | Events | USD |
|---|---:|---:|
| 2024-02 | 2 | $6.99 |
| 2024-04 | 2 | $14.99 |
| 2024-06 | 2 | $55.00 |
| 2024-07 | 4 | $64.98 |
| 2024-08 | 3 | $14.73 |
| 2024-09 | 32 | $591.18 |
| 2024-10 | 33 | $436.63 |
| 2024-11 | 7 | $95.31 |
| 2024-12 | 4 | $70.00 |
| **Total** | **89** | **$1,349.81** |

Top dates: 2024-10-30 (17 / $272.39), 2024-09-27 (11 / $193.28),
2024-09-28 (6 / $178.35), 2024-09-29 (8 / $132.56), 2024-10-26 (3 /
$60.00), and 2024-11-14 (4 / $55.33). The Sep-Oct 2024 cluster is clear.

wings TTS slice: 46 rows / $117.79, with 30 bans and 16 superchats. Top dates
are 2024-04-09 ($26.07), 2024-07-25 ($20.00), and 2024-01-24 ($15.00). There
are no "Wings Clone" mentions. The slice is much thinner than lolcowlive and
spreads across 2023-2024.

## 5. Stream-history patterns

lolcowlive has 145 stream rows. Monthly aggregates:

| Month | Streams | Superchat | Bans |
|---|---:|---:|---:|
| 2024-02 | 10 | $3,948.03 | 370 |
| 2024-03 | 14 | $2,842.93 | 270 |
| 2024-04 | 14 | $10,783.06 | 224 |
| 2024-05 | 16 | $7,132.60 | 108 |
| 2024-06 | 8 | $1,209.30 | 72 |
| 2024-07 | 10 | $12,907.54 | 242 |
| 2024-08 | 11 | $7,874.74 | 353 |
| 2024-09 | 15 | $30,843.84 | 310 |
| 2024-10 | 18 | $16,790.43 | 251 |
| 2024-11 | 15 | $12,293.77 | 327 |
| 2024-12 | 14 | $11,475.35 | 190 |

Top stream: 2024-09-27 17:05:03, 9h8m, 4,732 average viewers, $10,560.06,
37 bans. Other high-revenue rows: 2024-09-28 ($8,044.35), 2024-09-29
($5,344.24), 2024-11-05 ($3,530.86). Top bans include 2024-02-22 (118),
2024-07-22 (76), 2024-08-05 (71), 2024-02-06 (65), and 2024-08-03 /
2024-03-19 (64 each). September is the revenue peak; October has the most
streams (18); November has the most bans (327) but a lower total.

Missing values: 67 rows with no average-viewer value, 14 with zero/blank
superchats, and 16 with zero/blank bans. Max duration is 548 minutes. The
stream table has 145 rows while the event TSV has 149 distinct log IDs; the
four-file difference is the same archive-log coverage caveat as above.

wings has 671 stream rows, 428 with no average-viewer value, and 167 with
zero/blank bans. Max duration is 3,098 minutes (51h38m) on 2024-11-11
11:00:05, with 373 viewers, $132.86 superchat, and 54 bans. That is the only
row above 1,000 minutes and is a likely data anomaly. Top superchat rows:
2023-05-16 ($2,578.89, no viewer/ban data), 2024-04-19 ($1,421.89, 296
viewers, 31 bans), 2023-05-17 ($962.39), 2024-04-11 ($853.94, 187 viewers,
25 bans), and 2024-04-15 ($701.14, 202 viewers, 47 bans). The stream table has
671 rows while the event TSV has 671 distinct log IDs; the archive has 672 log
files, so the one-file caveat applies.

The 51h38m row is in the source HTML, not a parser artifact:
`remote_wings/html/index.html` lines 267–272 link `1731340805.html`. The parsed
linked log contains 185 events from 2024-11-11 16:00:05 to 18:37:20 UTC
(2h37m15s), one `start`, no `end`, 54 bans, and $123.32 in superchats. The HTML's
11:00:05 is five hours before the log's 16:00:05 UTC, so the row's timezone/log-
boundary treatment is also unclear. The row's $132.86 is $9.54 higher and its
51h38m duration is far longer than the log span; the parsed log does not cover
the full stated duration. The ban count matches. This is a source/log coverage
discrepancy, not proof of a 51-hour stream; keep the row flagged and do not use
its duration as a typical stream length.

### Correlations and parser sensitivity

`analyze_correlations.py` uses a strict duration parser that requires both
"Hours" and "Minutes". That is why the deep dive's n values are lower than the
full row count. A lenient parser accepts "56 Minutes" and other hour-only or
minute-only durations.

lolcowlive:

| Pair | Strict (deep dive) | Lenient full rows |
|---|---:|---:|
| superchat vs duration | r=0.809, n=116 | r=0.772, n=145 |
| bans vs viewers | r=0.477, n=78 | r=0.389, n=69 |
| bans vs superchat | r=0.351, n=145 | r=0.314, n=129 |
| bans vs duration | r=0.360, n=116 | r=0.414, n=129 |
| superchat vs viewers | r=0.234, n=78 | r=0.234, n=78 |

wings:

| Pair | Deep dive strict | Lenient full | Lenient, excluding 2024-11-11 |
|---|---:|---:|---:|
| superchat vs duration | r=0.105, n=661 | r=0.112, n=671 | r=0.219, n=670 |
| bans vs viewers | r=0.148, n=243 | r=0.147, n=242 | r=0.145, n=241 |
| bans vs superchat | r=-0.004, n=671 | r=0.104, n=504 | r=0.104, n=503 |
| bans vs duration | not reported | r=0.197, n=504 | r=0.415, n=503 |
| superchat vs viewers | not reported | r=0.048, n=243 | r=0.049, n=242 |

The wings differences are method-dependent. The deep dive's bans-vs-superchat
value uses 671 rows with missing bans treated as zero; the pair-complete
calculation is 0.104 with n=504. The 51h38m outlier materially affects the
duration correlations: excluding it raises superchat-vs-duration from 0.112
to 0.219 and bans-vs-duration from 0.197 to 0.415. The qualitative conclusion
is unchanged: lolcowlive's duration is the strongest superchat correlate;
wings is weak, sparse, and not comparable. These are descriptive, not causal.

## 6. Transcript and media content

13 videos were attempted. 7 succeeded with `.info.json` + `.en.vtt`; 6 failed:
4 with HTTP 429 and 2 with age gates.

Successful VTTs:

| Video | Cues | Characters | Duration | Empty cues |
|---|---:|---:|---:|---:|
| `3LoIDriadHc` | 18,913 | 2,029,490 | 20,691 s (5h45m) | 413 |
| `BH_01_snw1w` | 4,741 | 504,861 | 6,835 s (1h54m) | 251 |
| `GsNb9m27uHg` | 29 | 995 | 50.4 s | 6 |
| `VT6B4KoGPGE` | 11,383 | 1,198,014 | 14,877 s (4h08m) | 549 |
| `XCa3ON5LxmU` | 1,059 | 116,572 | 995 s (16m35s) | 2 |
| `tJ54InTdU2A` | 755 | 78,605 | 758.6 s (12m39s) | 14 |
| `vFn9arsCdVk` | 1,884 | 169,952 | 2,859.8 s (47m40s) | 172 |

The caption text is substantive, not storyboard-only. `GsNb9m27uHg` is a short
48-second video with 29 cues/995 characters; the larger files have many cues
and long text runs. Empty cues are common in music/blank passages, not a sign
of a missing track. Character counts are text characters after cue markup and
blank lines; they are not file sizes.

The `.info.json` files contain `automatic_captions` keys for 157 and 175
language codes respectively, all in `json3` format. Those are YouTube
auto-translate metadata, not 157/175 downloaded tracks; only English `.en.vtt`
files were produced. The 9.8MB info JSON for `vFn9arsCdVk` is metadata size,
not transcript size.

The six failures:

- Age gate (2): `2XlBhfUhftM`, `g2mt57NqDsc` — "Sign in to confirm your age";
  no cookies used.
- HTTP 429 (4): `CwqLbvviqhw`, `szBiMiToE28`, `kqye7c1RDZc`, `2IvYSbYX_68` —
  subtitle download rate-limited. Retries with delays did not clear it.
- `CwqLbvviqhw` web-client retries reported DRM protection; `android,ios`
  reached subtitle lists but only storyboard `sb0`-`sb3` formats, with no
  video/audio and no text VTT. All four 429 IDs were retried with web clients
  and each reported DRM; all four also return only storyboard formats under
  `android,ios`. The immediate error was 429, but the accessible source is
  storyboard/image-only. This is not proof the videos contain no captions, but
  no text VTT exists in the accessible formats.

`media_manifest.tsv` has 17 rows: 13 `ytsearch` rows with owner/title metadata
and 4 `bing_media` rows with blank owner/title (`qB7kLilZWwg`, `yB-a7wPuDt4`,
`3yFV9U4qwSw`, `5qm8PH4xAss`). All 13 transcript IDs are `ytsearch`; the four
`bing_media` entries are media-only extras. The manifest therefore has 13
metadata-complete leads and 4 media-only rows, not 17 equally documented
videos.

## 7. Supabase table-count cross-check

`supabase_table_counts.tsv` has 79 rows:

- 57 returned HTTP 200: 26 nonzero / 31 zero visible.
- 16 returned HTTP 400, 3 returned HTTP 401, 2 returned HTTP 500, 1 returned
  HTTP 404.
- Across all 79 rows: 26 nonzero / 53 zero/error.

Largest nonzero tables: `membership_events` 261,564; `superchat_events`
237,176; `lcx_trades` 12,962; `youtube_revenue_history` 8,703;
`youtube_connections` 7,365; `live_streams` 4,911; `youtube_memberships`
2,847; `sync_logs` 1,962; `trending_polls` 1,695; `election_votes` 523.

All voice/job tables (`host_voices`, `vod_audio_prep_jobs`, `voice_clone_jobs`,
`tts_overlay_tokens`, `tts_show_config`) show 0 visible rows. Zero under the
anon key/RLS is not proof the server table is empty; it means no rows were
readable with that key. The membership/superchat counts are large, while the
voice/job tables are zero-visible in this snapshot. The fuzz probe also shows
404 for `add_host_source_channel` and `admin`, and 401 for
`admin-discord-chat`; 401 indicates deployed/auth-required, while 404 does not
prove absence.

## 8. What holds, what needs a caveat, and what is not established

Holds:

- The lolcowlive and wings event row counts, event-type counts, TTS slice
  counts/sums, monthly stream table, top stream/ban rows, and 7/13 transcript
  count are reproducible from the parsed files.
- The 17 "Wings Clone" rows / $272.39 and the top $49.99 / $99.99 / $100.00
  TTS items are present.
- The media manifest split (13 `ytsearch` / 4 `bing_media`) and the
  79-table / 26-nonzero / 53-zero count are present.

Needs a caveat:

- The empty hash is an aggregate bucket; do not rank it as a donor. Top real
  donors are the hashes listed above.
- lolcowlive reconciles exactly; wings has a $38.31 event/stream-history gap
  and an $188.15 event/empty-aggregate gap. The wings gap is unresolved.
- The 2024-11-11 51h38m wings row is a likely anomaly; it changes the
  duration correlations when excluded.
- Correlation n values depend on the duration parser. The deep dive's strict
  parser is reproducible but not the only valid parse; report the parser with
  the n.
- The four 429 transcripts are storyboard/image-only under `android,ios`, with
  one DRM-protected web attempt; the two age-gated IDs remain age-gated. "429
  is a rate limit" describes the immediate error, not the full accessibility
  result.
- The media manifest has four `bing_media` rows with no owner/title; they are
  media-only extras, not 17 equally documented videos.
- Zero-visible voice/job tables and 404/401 results are metadata-only; they
  are not proof of empty server tables or absent endpoints.

Not established:

- That any of this reflects internal architecture, consent practices, a
  hosted clone, a revenue split, or unauthorized use.
- That the empty-hash rows are separate donors or that the top hashes are
  real people.
- That the unavailable transcripts contain no captions, or that the 429/DRM
  results generalize beyond the tested clients.
- That the 145/671 stream rows are a complete census of every stream; they
  are the parsed archive rows.

## 9. Reproducibility

All figures come from the local TSVs and manifest listed in section 1. The
correlation script is `analyze_correlations.py`; it prints the strict values
and the top per-1,000-viewer lists. The VTT counts come from parsing cue
blocks and timestamps in the `.en.vtt` files. The transcript status list is
`transcripts_status.tsv`. The media and Supabase counts are
`media_manifest.tsv` and `supabase_table_counts.tsv`.

No credentials, tokens, passwords, or connection strings were used for this
content analysis, and the public repo contains none. The public repo should
keep `chunks_cache/` local/ignored and keep `lolcow_osint.db` out of shareable
artifacts. This note is a working audit, not a public claim file.