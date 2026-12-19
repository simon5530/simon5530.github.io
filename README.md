# Four-homepage shared counter (2026-12-19)

The portfolio homepages `/` and `/en/` and RallyPaw homepages `/rallypaw/` and `/rallypaw/zh-Hant/` now share the existing GoatCounter `/portfolio-home` bucket and public footer total. The original 2026-12-11 total is retained; RallyPaw contributes only from this deployment, with no historical backfill. These are page views, not unique people. The two other RallyPaw privacy/support route pairs do not load the counter. No provider, credentials, account settings or per-page buckets were added.

The same cookie/referrer/storage/query and GPC/DNT/automation/frame/preview protections remain. Both RallyPaw website-policy paragraphs now disclose this website-only counter, separately from unchanged optional in-app TelemetryDeck analytics. Counts can remain cached up to four hours.

Run `node verify_counter.mjs`, `python3 verify_counter.py`, `python3 verify_site.py`, `python3 verify_rallypaw.py` and `python3 verify_app_store.py`. The maintained counter source oracle now pins published baseline049911f and permits only this exact expansion; the former Dec11 normalizer already failed on the subsequent authorized App Store CTA before this task and remains available in Git history. No unrelated historical content/media gate was silently redefined as passing.

---
# Follow-up copy and role layout (2026-12-13, 19:58 request)

Removed the homepage self-introduction prefix and exact requested review note
in both languages. Simplified all four dated download paragraphs to ClawHub
total downloads with the same profile source; 600+ is still the profile aggregate,
not Carbon Accounting Review alone. Both homepages and resumes now separate
Manager (2025–2026) and Senior Consultant (2024–2025) onto distinct lines and
associate the department with Deloitte. No title, dates or credentials changed.

Run `python3 verify_copy_revision.py` as well as the existing validators. It
compares all 28 public files against published baseline 529a5fc and permits only
the exact six-page replacements. Earlier records below remain historical.

---
# Requested website refresh (2026-12-13)

This revision updates both portfolio homepages and carbon-review case pages to
**600+ total downloads across two published skills**, dated 2026-12-13. The
requester’s dashboard screenshot showed 628; the public profile independently
showed 628 on the same date: https://clawhub.ai/simon5530 . This is an aggregate,
not Carbon Accounting Review alone, and does not describe the other skill’s use.

Both resumes remove only the three specifically requested note paragraphs.
Deloitte target-strategy wording is now 執行 / Implemented. Formal certificate
titles and dates remain unchanged.

RallyPaw has refreshed English and Traditional Chinese showcase pages, six
metadata-stripped native simulator screenshots with synthetic data, and
source-backed feature descriptions. Test-copy labels are retained; these images
do not establish physical-device performance, release readiness or user results.
The app remains in limited TestFlight testing, without a public download link.
The mascot, existing app privacy/support HTML, root policies, Gog pages,
portfolio styles and homepage-counter implementation remain unchanged.

Run `python3 verify_refresh.py` plus all existing validators. The new exact-scope
regression pins reviewed RallyPaw files/assets in `refresh-reviewed-assets.tsv`
and applies only six explicit portfolio transformations. Historical talk-removal
and counter oracles are retained, not disabled. Earlier records below apply to
their original payloads and are superseded only within this explicit scope.
Private operational evidence is not included in the public repository.

---
# Shared homepage counter (2026-12-11)

The requester approved GoatCounter and public aggregate counts. Only / and /en/
load the local portfolio-counter.js and share /portfolio-home in simon5530.goatcounter.com.
The start date is the deployment date, 2026-12-11; no historical traffic is imported.
This is pageviews, not unique people. Public values may be cached up to four hours.
GPC/DNT skip counting; preview hosts, frames and automated browsers make no requests.
Only aggregate totals are public; the dashboard remains private. Sessions,
referrers, user-agent, screen size, location, language and individual-hit storage
are disabled in the provider settings. Requests omit cookies and referrers; no
query strings, actual page title or screen data are sent. IP and connection
metadata are still processed by GoatCounter; this is not zero-data collection.
No raw account credentials or API keys are needed in the public repository.

This narrowly supersedes the previous no-analytics/no-script constraint for the
two homepages only. All app/legal pages and CSS remain unchanged. Source tests
restrict the one local deferred script to those two routes and preserve all other
checks. Run python3 verify_counter.py and node verify_counter.mjs in addition to
the existing validators. Initial 404 JSON with count zero is an empty bucket,
not a made-up zero; failures display unavailable. Browser/privacy blocking may
undercount. Automated/mock verification creates no recorded views; any real-browser
smoke-test visits are operational checks, not evidence of external audience.

---
# Simon Huang personal portfolio and app information

## Bilingual portfolio: publication approved (2026-12-10)

The bilingual site pairs Traditional Chinese (default `/`) and English (`/en/`)
for the homepage, printable resume, Gog app information and a focused
Carbon Accounting Review project page. The revised portfolio gives sustainability
transformation and AI transformation equal prominence. It uses static language
links, self canonicals, reciprocal hreflang and Chinese x-default URLs.
The requester approved publication of this revised content on 2026-12-10 after
reviewing bilingual desktop and mobile previews. Earlier publication records
below remain historical evidence for the previous payload only.
`portfolio.css` is the new system; `style.css` and the root policies remain
unchanged. RallyPaw is a separate, unchanged subsite linked from the portfolio.

Read `DESIGN.md` for the Hallmark direction and content boundaries, and
`ACCEPTANCE.md` for the checks and remaining verification limits. Run both
`python3 verify_site.py` and `python3 verify_rallypaw.py`. No dependency install
or build is needed. For a local preview, serve this directory with
`python3 -m http.server 8767 --bind 127.0.0.1`, then visit
`http://127.0.0.1:8767/`. Do not use file URLs: links are origin-root-relative.

The Gog upstream skill listing is https://clawhub.ai/steipete/skills/gog .
It is not Simon’s own listing or authorship claim. Original homepage copy is
retained in `/gog/`, with local CSS, personal-site navigation and a short
implementation/upstream distinction added. No original resume PDF or slide deck
is included.

Historical service readback (not changed by this local draft): on 2026-12-10, the Google Auth Platform Branding
application homepage was saved as https://simon5530.github.io/gog/ and confirmed
after reloading the console. The application name, privacy policy URL and terms
URL were unchanged. This confirms the saved URL, not brand/scope verification or
a separate published-brand version. Keep the ownership meta tag at root and
retain `/privacy/` and `/terms/`. These root policies describe Gog, not consulting or RallyPaw.


## Bilingual route pairs

| Traditional Chinese | English |
| --- | --- |
| / | /en/ |
| /resume/ | /en/resume/ |
| /gog/ | /en/gog/ |
| /work/carbon-accounting-review/ | /en/work/carbon-accounting-review/ |

Root /privacy/ and /terms/ remain original Traditional Chinese policies, not
translated by this draft. English navigation labels that language explicitly.
All /rallypaw/ content and existing bilingual routes remain unchanged.
LinkedIn: https://www.linkedin.com/in/shanglun-huang/ .

### Biography and project corrections

Use the owner-corrected experience/qualifications in the two web resumes:
Deloitte Manager 2025–2026 and Senior Consultant 2024–2025 (Strategy, Risk &
Transactions Sustainability); Qualcomm Engineer 2021–2024; NYCU Research
Assistant 2019–2021. DNV ISO items are training certificates, not external-auditor
certification. AWS Certified AI Practitioner is 2025, not 2026. No certificate
numbers, phone, client names or original PDF/slides are included.

Carbon Accounting Review is a real public text-review skill connecting GHG
inventory/verification experience to evidence, unit and boundary checks. It is
not a calculator, factor database, audit opinion or certification, and does not
replace professional judgment. Parent-verified public ClawHub statistics were
419 downloads as of 2026-12-10; public copy uses date-labelled 400+ downloads with
a source link, not the unsupported 500+ figure. Downloads do not establish users,
customers, review effectiveness or emissions reductions. Source:
https://clawhub.ai/simon5530/skills/carbon-accounting-review .

### Scoped removal (2026-12-11)

At the requester’s direction, remove the bilingual homepage talk feature and
both talk pages. Remove their resume/case links too, with no redirects or replacement
content. Other HTML, CSS, images and protected app/legal content stay unchanged
except those six exact removal edits. Run `python3 verify_talk_removal.py` in
addition to the three existing checks. The original site validator changes only
its two obsolete talk requirements; the bilingual validator checks this exact
adaptation and all remaining preservation/SEO/qualification guards. Previous
10-page browser observations below apply to the earlier payload, not this removal.

### Previous bilingual verification boundary (2026-12-10)

Both original validators and git diff --check pass locally. The additional
`python3 verify_bilingual.py` passes for the ten bilingual pages and checks
protected bytes against published baseline 7c63b478b79b2b9f29e0f09327534336a79be6c4.
The operator subsequently created a dedicated managed preview profile. Native
Chromium checks found no horizontal overflow in 36 page/width observations;
bilingual homepage desktop/mobile screenshots were self-reviewed. All five
static language-switch pairs loaded matching pages in both directions; bounded
keyboard focus/skip tests passed. A print-only keep-with-next repair prevents
a stranded role heading/date. Native resume PDF previews are Chinese two pages
and English three pages, with all pages reviewed. The tool outputs Letter
(612x792pt), not A4: actual A4 pagination remains explicitly unverified.
No authenticated personal profile or unsupported renderer was used. See
ACCEPTANCE.md for evidence, exact coverage and remaining review limits.
No upstream Hallmark executable helpers were run and no aggregate gate counts
are claimed. The earlier deployment/screenshots are not evidence for this draft.
Pre-publication implementation did not change remote metadata, auth/config
or services, install dependencies or expose original attachments. Publication
of this approved revision uses the existing main-branch GitHub Pages source.

## Previous Gog site and publication context

Canonical site: https://simon5530.github.io/

The previous site contained public static app information, privacy policy
and terms for a personal Gog/OpenClaw integration. This revision adds the
public portfolio pages described above. It contains no application
backend, OAuth callback endpoint, account data, OAuth client files or tokens.

## Current files and publishing

- `gog/index.html`: app homepage; `privacy/index.html`: privacy policy;
  `terms/index.html`: terms; `style.css`: local stylesheet.
- `.nojekyll`: serve these files directly, without a build tool or dependencies.
- GitHub Pages source: `main` branch, `/` directory, HTTPS.
- `verify_site.py`: dependency-free local checks; run `python3 verify_site.py`.

The saved Gog branding URLs are `/gog/`, `/privacy/` and `/terms/` on the above
origin (console reload readback 2026-12-10). Google OAuth branding has previously
accepted and saved the authorized domain
`simon5530.github.io`. Google Search Console has verified this site's ownership
using its issued HTML meta tag. Keep that public meta tag in the homepage after
verification; it is an ownership proof, not an OAuth secret.

Publishing the site does not publish the OAuth application, verify its brand,
verify sensitive scopes, or prove that refresh tokens are free of Testing expiry.
Those require separate Google-side readback.

## RallyPaw subsite — approved publication, 2026-12-09

A separate /rallypaw/ tree prepares the RallyPaw brand homepage, app-specific
privacy policy and support page in English and Traditional Chinese. At that publication, the existing
root, Google verification meta tag, privacy and terms files were unchanged.
The owner approved the exact six-page public content and publication on2026-12-09. The subsite contains only intended public app information, approved brand art and the expressly approved operator name/contact: 黃上倫 (SHANG LUN HUANG), e34034069@gmail.com. No app source or private operation receipts belong in this subsite.

Run python3 verify_rallypaw.py in addition to existing checks. The policy describes actual local queue limits and the absence of app-configured automatic server deletion or an in-app server deletion feature; it does not invent vendor retention days or claim SDK-only anonymization guarantees. Provider infrastructure remains governed by its published policies. The effective date is2026-12-09. Publishing the policy does not certify
legal compliance or Apple acceptance. After deployment, verify all HTTPS URLs,
then enable the guarded public-site links in the app and update ASC metadata.

## Editing and verification

Edit these canonical files in place. Before publication, review the exact diff
for private content and scan both the tree and all reachable Git history with
Gitleaks. Verify local links and the deployed pages. Keep private operational receipts, unapproved identities, credentials and setup logs outside this repository. Only the specifically approved RallyPaw operator identity/contact may appear in its public policy. No analytics, external fonts, scripts, forms or OAuth
callbacks should be added to this informational site.

The privacy policy is also an operating constraint: before sending Google API
data to any configured external processing service, confirm its settings and
terms meet Google's Limited Use requirements, including no general-purpose
model training. If unverified, stop that transfer; do not claim this static
policy alone enforces or certifies provider behavior.

Official references:

- https://support.google.com/cloud/answer/15549049
- https://support.google.com/cloud/answer/13464323
- https://support.google.com/webmasters/answer/9008080
- https://developers.google.com/terms/api-services-user-data-policy
- https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
