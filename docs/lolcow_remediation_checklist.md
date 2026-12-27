# Lolcow.co Remediation Checklist

Generated: December 2026
Investigation: lolcow.co Voice Cloning Infrastructure
Source: ./lolcow_osint.db

## Priority Matrix

### 🔴 High Priority (Immediate Action Required)

1. **Finding #1**: Broken DELETE URL template in admin-manage-manual-token
   - **Severity**: medium
   - **Subsystem**: infra_ops
   - **Source**: AdminUsers-EplhYR4X.js
   - **Issue**: DELETE branch calls fetch(`undefined/functions/v1/admin-manage-manual-token?user_id=${s.id}`) instead of using the configured Supabase base URL
   - **Remediation**: Replace `undefined/functions/v1/...` template in the DELETE branch with the configured Supabase base URL or `supabase.functions.invoke('admin-manage-manual-token', ...)`
   - **Status**: Pending

### 🟡 Medium Priority (Important but not immediate)

2. **Finding #6**: Hardcoded Google Maps API key and Shopify lolcowmedia admin draft-order URLs in Host Merch
   - **Severity**: medium
   - **Subsystem**: merch_shop
   - **Source**: AdminHostMerch-CtoorjKR.js
   - **Issue**: Dynamically loads https://maps.googleapis.com/maps/api/js with key «redacted:AIza…» and builds https://admin.shopify.com/store/lolcowmedia/draft_orders/ links
   - **Remediation**: Restrict the Google Maps API key by HTTP referrer and enabled APIs (or rotate it), and keep internal Shopify admin draft-order URLs server-side
   - **Status**: Pending

3. **Finding #7**: External bot-api.lolcow.co report-card endpoint and static token in Super Chats admin chunk
   - **Severity**: medium
   - **Subsystem**: streaming_content
   - **Source**: AdminSuperChats-D_Uhd86X.js
   - **Issue**: Calls https://bot-api.lolcow.co/api/report-card/generate with a constant static `ra` value (32 hex chars; SHA-256 `a8e9009a704c8f4afe9a5eea14d7efb36bf2725498ca0a23218268c74c59b2f1`) and bulk-queues VODs in chunks of 100 into superchat_scan_queue
   - **Remediation**: Rotate the static `bot-api.lolcow.co` token and proxy `/api/report-card/generate` through an admin-authenticated Supabase Edge Function
   - **Status**: Pending

4. **Finding #8**: Second hardcoded Google Maps API key in Prize Claim chunk
   - **Severity**: medium
   - **Subsystem**: merch_shop
   - **Source**: ClaimPrize-BaTck1tP.js
   - **Issue**: Loads Google Maps Places script with literal key prefix «redacted:AIza…» (also shared in HostMerch-1GwZwV-B.js via «redacted:AIza…»)
   - **Remediation**: Apply HTTP referrer and Places API-only restrictions to the second Google Maps key in `ClaimPrize` and consolidate keys
   - **Status**: Pending

5. **Finding #9**: Client-computed fingerprint and IP hashes passed to submit_votes_atomic RPC
   - **Severity**: medium
   - **Subsystem**: streaming_content
   - **Source**: YouTubeLinkTest-CVfJoLnb.js
   - **Issue**: Collects browser visitorId (with crypto.randomUUID fallback) and invokes get-client-ip before calling rpc('submit_votes_atomic', {p_user_id, p_channel_id, p_fingerprint_hash, p_ip_hash, p_allocations})
   - **Remediation**: Derive client IP and telemetry hashes server-side inside an Edge Function or `submit_votes_atomic` instead of accepting client-computed `p_fingerprint_hash` and `p_ip_hash`
   - **Status**: Pending

6. **Finding #12**: Client-side SHA-256 salt and DJB2 fallback in Se() hash helper for voting telemetry
   - **Severity**: medium
   - **Subsystem**: streaming_content
   - **Source**: YouTubeLinkTest-CVfJoLnb.js
   - **Issue**: Se(l) appends a literal base64 salt suffix (65 chars; SHA-256 `0ff5dfa7f1ad1d53a94af7b121b272c9a33a40d09d49f1c3d344fdda820dd19e`) and computes SHA-256 via crypto.subtle or a 32-bit dev-fallback hex hash before submit_votes_atomic
   - **Remediation**: Remove the hardcoded salt string from `Se()` in client JS and reject non-cryptographic `dev-fallback-` hashes on the backend
   - **Status**: Pending

### 🟢 Low Priority (Quality improvements)

7. **Finding #5**: Client-side admin_activity_log isolation and layout-level Te() auth check without role guard
   - **Severity**: low
   - **Subsystem**: infra_ops
   - **Source**: AdminLayout-C1LI6IBQ.js
   - **Issue**: admin_activity_log inserts/queries appear only in AdminLayout-C1LI6IBQ.js via ca(); Te() verifies auth and reads profiles.discord_username without checking user_roles inside the layout shell
   - **Remediation**: Apply role guard checks inside the admin_activity_log within the layout shell
   - **Status**: Pending

8. **Finding #11**: Client-supplied score, coins, and replay payload in submit_crossing_score RPC
   - **Severity**: low
   - **Subsystem**: moderation_core
   - **Source**: Crossing-Bm-xSwqv.js
   - **Issue**: Calls rpc('submit_crossing_score', {p_score, p_coins, p_seed_date, p_display_name, p_replay}) with client-supplied values and falls back p_display_name to 'Cow' when profile/metadata names are unset
   - **Remediation**: Validate score, coins, and replay payload server-side; derive display_name from authenticated user profile
   - **Status**: Pending

9. **Finding #2**: Live UI references to lolcow-tts repo, seed script, and Phase 1/2 rollout
   - **Severity**: info
   - **Subsystem**: voice_tts
   - **Source**: AdminTtsShow-sXAK19hc.js
   - **Issue**: UI string mentions scripts/seed-test-show.ts in lolcow-tts for Phase 1 and notes self-service token minting is planned for Phase 2
   - **Remediation**: Update UI references as Phase 1 completes and Phase 2 token minting implementation is finalized
   - **Status**: Pending

10. **Finding #3**: Client-side ticker-to-Discord-ID resolution and LcxMemberNotFoundError
    - **Severity**: info
    - **Subsystem**: lcx
    - **Source**: useLcxTrader-BVQnawCz.js
    - **Issue**: Resolves ticker via lcx_members.discord_user_id before calling lcx_check_trade_eligibility and maps MEMBER_NOT_FOUND RPC errors to LcxMemberNotFoundError
    - **Remediation**: Ensure proper error handling and Discord ID resolution logic
    - **Status**: Pending

11. **Finding #4**: Action-routed giveaway-discount-codes function and legacy query key invalidation
    - **Severity**: info
    - **Subsystem**: merch_shop
    - **Source**: AdminGiveawayClaims-Cjpfc5w1.js
    - **Issue**: Dispatches generate/revoke/regenerate actions via giveaway-discount-codes and invalidates three overlapping query keys (giveaway-discount-codes, discountCodes, discountCode)
    - **Remediation**: Consolidate query keys and ensure proper invalidation logic
    - **Status**: Pending

12. **Finding #10**: Additional lolcow.co subdomains in bundle: checkout.lolcow.co and discord.lolcow.co
    - **Severity**: info
    - **Subsystem**: infra_ops
    - **Source**: Banners-Dtr9nM58.js
    - **Issue**: checkout.lolcow.co serves Shopify /cdn/shop/files/ merch assets in Banners-Dtr9nM58.js; discord.lolcow.co appears in og:image/twitter:image meta tags
    - **Remediation**: Document subdomain purposes and ensure proper security headers
    - **Status**: Pending

---

**Total Findings**: 12 (6 medium, 2 low, 4 info; #1 is grouped under High Priority for immediate action but is severity medium)
**Critical Path**: Address all 6 medium-severity findings first  
**Next Step**: Begin remediation with Finding #1 (DELETE URL template) and Finding #12 (SHA-256 salt)

**Reconciliation:** The root checklist uses section headings (6 medium, 2 low, 4 info) and marks 11 findings `[x]` / #10 `[ ]`. This checklist marks all 12 Pending. Because Finding #1's broken DELETE URL is still present, `[x]` cannot mean "fixed"; it likely means documented/acknowledged. Add a Status column and define the checkbox semantics. The root security audit's 8 hardening items include three not in this 12-item list (`sync-election-candidates`, `shopify-storefront`, `verify-youtube` / `voice-clone-tts-test`), so this checklist is a prioritized subset, not exhaustive. See `docs/remediation_reconciliation.md`.