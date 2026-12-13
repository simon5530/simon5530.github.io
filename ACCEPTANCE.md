# Follow-up copy/layout acceptance (2026-12-13, 19:58 request)

- PASS: verify_copy_revision.py (28 public files against published 529a5fc;
  six exact HTML transformations only), verify_refresh.py and all existing
  site, RallyPaw, bilingual, talk-removal and counter validators; 17 mocked
  counter cases; git diff --check. Both original site/RallyPaw validators unchanged.
- Independent read-only source review found the six HTML changes in scope.
  Two stale bilingual assertions were narrowed to the authorized copy revision;
  retained case-page scope checks and exact historical byte oracles still pass.
- Native Chromium checked six routes at 390 and 1280 CSS px (12 combinations):
  no measured horizontal overflow. Both homepage experience blocks were visually
  reviewed at both sizes, plus both mobile resume experience sections and an
  uncropped mobile Chinese resume viewport. Roles render on separate lines.
- No CSS, script, RallyPaw or app/legal asset changes. No new dependencies.
  Fresh print pagination, exhaustive keyboard, screen-reader and linguistic
  certification were not performed for this small copy revision.
- Publication requires the exact Pages commit to build and anonymous HTTPS
  readback matching all 28 public files; private receipts remain outside Git.

Earlier evidence below applies to its original payload, not this follow-up.

---
# Current requested refresh: local acceptance (2026-12-13)

- PASS: verify_refresh.py, verify_site.py, verify_rallypaw.py, verify_bilingual.py,
  verify_talk_removal.py, verify_counter.py, verify_counter.mjs (17 mocked cases),
  and git diff --check. Six additional in-memory unauthorized-change probes were
  rejected without modifying sources. Both original site/RallyPaw validators
  remain unchanged. Historical oracles normalize only exact reviewed changes.
- The two Game Center policies already published in task-start remote HEAD
  07129f380a446cab26be37c792a9f9ccac9acb21 remain byte-identical. Older baseline
  differences are not newly authorized policy edits. All other non-requested
  public HTML/CSS/image/script files are preserved against task-start HEAD.
- Download evidence: requester screenshot and independent public-profile readback
  both show 628 on 2026-12-13. All four public download paragraphs explicitly
  say two-skill aggregate 600+; no second-skill purpose or audience claim.
- Parent reviewed all six synthetic native screenshot derivatives. Source/output
  SHA256 and decoded RGB equality were independently checked. Metadata removed;
  no crop, UI repaint, generated native screen, device frame or private identity.
- Parent native Chromium: six portfolio routes at 390px and homepage/resume pairs
  at 1280px had no horizontal overflow. RallyPaw en/zh-Hant at 320/390/768/1280px
  had no horizontal overflow, with every image loaded. Both desktop/mobile
  galleries and desktop portfolio/resume layouts were visually self-reviewed;
  both directions of RallyPaw language navigation were clicked successfully.
- Current native Letter print previews: both resumes are two pages; every page
  directly reviewed, without clipping or stranded role headings. A4 is untested.
- Preview request log contained no GoatCounter requests. Existing counter,
  consent behavior and app/legal collection boundaries are unchanged. Gitleaks
  found no secrets in the current tree or ten reachable historical commits.
- These checks do not certify screen-reader behavior, linguistic perfection,
  legal compliance, physical Watch responsiveness or Apple availability.
  Publication completion requires exact Pages commit and anonymous HTTPS byte
  readback of changed pages/assets. Private receipts stay outside public Git.

Historical observations below apply to the earlier payloads only.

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

Current bounded verification: all Python validators and 17 mocked JS cases pass.
Native Chromium preview at 320/390/1280px in both languages (6 observations)
showed no horizontal overflow and no GoatCounter requests from previews. Both
390px counter/footer captures were visually self-reviewed. No CSS changes.
Public HTTPS bytes, live recording and production display require post-push checks.

---
# Scoped talk removal (2026-12-11)

Requested: remove the homepage talk feature and its child page. Apply equally
to Chinese and English; remove incoming resume/case links. Deleted routes
should return 404, not redirect or retain an archived live page.

Verification for this revision: run verify_site.py, verify_rallypaw.py,
verify_bilingual.py and verify_talk_removal.py plus git diff --check. The new
regression checks exact six-page removal edits and byte equality for every other
published HTML/CSS/PNG asset against ea4228a. The site validator changes only
two obsolete talk requirements; the bilingual validator enforces that exact diff.
No CSS, RallyPaw, Gog, root legal, auth/config, or dependency changes.
Deployment completion requires the exact Pages commit, HTTPS hashes for all
remaining public assets and HTTP 404 for both removed routes.

The records below describe earlier payloads; their rendered/print observations
are historical and are not fresh visual certification of this removal revision.

---
# Bilingual portfolio acceptance: publication approved

## Current status (2026-12-10)
The requester explicitly approved publication of this revision on 2026-12-10
after receiving bilingual desktop/mobile previews. Pre-publication work did not
change remote metadata, auth/config or services, install dependencies or expose
original attachments. Native browser/loopback preview is recorded below. Older
deployment evidence remains historical and does not verify this revision.

## Implemented and source-reviewed
- Traditional Chinese default / and English /en/ for homepage, resume, talk,
  Gog app information and Carbon Accounting Review case.
- Each of the 10 translated pages has a self canonical, reciprocal zh-Hant/en
  alternate links, Chinese x-default and a real navigable counterpart link.
- Hero names sustainability transformation and AI transformation with equal
  typographic weight. Source-level hero checkpoint completed before sections:
  one lead sentence and two real links; both rendered folds subsequently checked.
- Carbon Accounting Review is the first case after the hero, not a speculative
  AI result. Date-labelled 400+ downloads links to ClawHub; parent’s public API
  observation was 419 on 2026-12-10. No 500+ claim or user/customer inference.
- Updated resume dates, responsibilities, credentials and training limitations.
  No assurance-issuance claim, original PDF or certificate numbers.
- Chinese talk main retained except the exact author byline; method and proposed
  30-day pilot retained. Chinese Gog main retained byte-for-byte; only shell/SEO
  and navigation changed. English policies are not invented: nav labels Chinese.
- LinkedIn in portfolio navigation/contact/resume; exact names; existing public
  project links, anchor IDs, iOS app creation and white toy poodle retained.
- Existing navy/ivory/sage tokens and passive local-asset model preserved.

## Current local test results
- python3 verify_site.py: PASS for all 18 HTML pages; links, anchors, headings,
  passive resources, ownership meta, CSS resolution/cycles, declared contrast
  pairs, focus/reduced-motion/mobile/print source guards, no credential/PDF/slide
  artifacts, and exact root policy/style hashes. Test file unchanged.
- python3 verify_rallypaw.py: PASS for six original pages and its source checks;
  test file unchanged.
- git diff --check: PASS.
- Additional bounded source comparison: PASS for all 10 pages’ canonical,
  hreflang, x-default and static counterpart links; all original IDs and anchor
  destinations retained across four existing edited HTML pages; 14 protected
  files byte-identical against HEAD (RallyPaw, legal/style and both validators);
  Gog main byte-identical; talk main unchanged except exact byline; palette and
  font role values retained. An initial comparison found the talk self-link
  missing from its new shell; it was restored and the full comparison passed.
- Build: not applicable; dependency-free static HTML/CSS.

## Parent source acceptance (2026-12-10)
Parent read all ten translated pages and the changed CSS/design documentation.
Corrected the English talk title to the full supplied English name. Added
verify_bilingual.py without changing either original validator; its checks PASS
for all ten pages, exact credential wording/years, dated download wording,
retained IDs/anchors, unchanged Gog main/talk facts and 14 protected files
against published baseline 7c63b478b79b2b9f29e0f09327534336a79be6c4.
Parent also compared protected file SHA-256 values with the pre-edit manifest.
Privacy checks are bounded source guards and manual review, not a universal
sensitive-data or legal certification.

## Native rendered and interaction acceptance (2026-12-10)
The operator created site-preview-20261210; native profile readback verified
its dedicated managed route on port 18802, with no cookie import. Browser start
reported headless Chromium, its own data directory and noSandbox=false. This
supersedes the earlier profile-creation blocker. No authenticated personal
profile, direct CDP, upstream renderer or permission/config change was used.
A loopback-only server served a snapshot of public HTML/CSS/PNG assets, not
Git, original attachments or private workspace files.

- All 36 native DOM observations found no horizontally overflowing elements:
  both homepages at 320/390/768/1280/1440/1920px; the other eight pages at
  320/390/1280px. At 1280x800, primary action bottoms are y=454.44 (zh) and
  y=496.59 (en), with headline and lead visible. Wide containers stay capped.
- Self-reviewed both desktop homepage folds, both 1440 full-page compositions,
  both 1920 folds and readable 390px homepage viewports (hero, practice, talk).
  Self-reviewed phone folds for talk, Gog and carbon case in both languages.
  No observed clipping in those images. No wholesale design/style changes made.
- Clicked all five language-switch pairs in both directions. Correct matching
  pages loaded. English policy links explicitly retain their Chinese label.
- Both homepage skip links appear at top=16 with immediate 3px focus outline;
  Enter moves to #main. An English continuation Tab reaches the main contact
  action rather than returning to header links. Ten sequential English hero/nav
  links each displayed a visible 3px outline. No email was sent and no external
  contact action was submitted. Browser page-error observation returned zero.
- Native PDF preview: Chinese two pages, English three pages. Reviewed all five
  original raster pages and the two changed English pages after repairing a
  stranded role heading/date with print-only .resume h3 + p break-after:avoid.
  No clipping or blank PDF pages observed; English third page has a short
  projects section, not missing content. All three validators and diff--check
  passed again after the print repair. The print repair does not affect screens.

### Explicit remaining limits
Native PDF files measure 612x792pt (Letter), despite CSS @page size:A4.
The supported browser pdf tool/CLI exposes no paper-size setting. These are
Letter print previews, NOT evidence of A4 pagination. Actual A4 pagination
remains unverified; no custom CDP/renderer workaround was used. This is a print
coverage limit, not a blocker to reviewing the static website for publication.
No real-device, exhaustive keyboard/screen-reader, legal or fresh-context
visual certification is claimed. This is parent visual self-review, not the
upstream Hallmark automated suite; no aggregate gate counts are claimed.
Gog and root policy styling intentionally remain outside the portfolio restyle.

Local evidence (outside the publish tree):
.validation/site-dual-profession-20261210/{rendered-layout-summary.json,
home-screenshots.json,phone-viewports.json,document-phone-folds.json,
interaction-checks.json,tab-traversal.json,final-print-review.json}.
The full-detail layout store attempt hit the session store quota after all 36
observations completed; the summary records their observed results honestly.
Final publication approval was received on 2026-12-10; deploy the reviewed
revision through the existing main-branch Pages source, then verify the exact
remote commit, Pages build and public HTTPS asset bytes separately.

---
## Historical acceptance, superseded for current draft
The following records the previous exact payload only, not this revision.

# Previous portfolio acceptance

Status: owner approved website publication and the repository description on 2026-12-10. Portfolio commit 8e804976003eb1782d1fe8dca3c5110dd292c29c was pushed to main and GitHub Pages reported built. HTTPS checks confirmed exact local bytes for all 12 HTML pages and both new stylesheets. Repository description was updated and read back. Google Auth Platform application homepage was saved as /gog/ and persisted after a console reload; brand/scope verification and any separate published-brand status are not established by that save.

## Implemented
- Personal homepage at /; not a redirect. Clear Gog, root policy and RallyPaw links.
- Original Gog homepage content retained at /gog/, with a local copy of its stylesheet, navigation, and an explicit upstream/implementation distinction.
- Printable web resume at /resume/; no original resume attachment.
- Accessible, no-script talk brief at /talks/ai-enterprise/; no original slide archive.
- Public content uses only the supplied biography and contact facts. Engineering/verification metrics remain scoped past experience; thirty-day pilot is a proposal, not proven ROI.
- No added dependencies, scripts, remote fonts, trackers or forms.

## Verification completed
- python3 verify_site.py: all 12 HTML pages, local targets/anchors, heading structure, passive resources, root ownership meta, CSS token resolution/cycles, contrast pairs, focus/reduced-motion/mobile/print source guards, no credential/PDF/PPT artifacts, exact policy/style preservation.
- python3 verify_rallypaw.py: existing test unchanged, six pages and contrast/token checks pass.
- git diff --check: pass.
- SHA-256 comparison: every tracked /rallypaw/ file unchanged. Root privacy/index.html, terms/index.html and style.css unchanged.
- Native managed Chromium: homepage no measured overflowing elements at 320, 390, 768, 1280, 1440 and 1920 CSS px widths. At 1280×800 headline, lead and both actions are visible; hero bottom y=623, primary action bottom y=523.
- Phone screenshots self-reviewed for homepage (390), resume (390), talk brief (390), Gog (320). No observed clipping in those captures. Talk and Gog DOM geometry also reported no overflowing elements.
- Keyboard Tab focused the homepage skip link with an immediate 3px outline and top=16px.
- Browser PDF generation of resume succeeded. First-page raster self-reviewed: clean typography and no observed clipping. Remaining print pages/pagination need final preview.
- Homepage resource observation showed only local CSS and a local favicon request; no third-party resource requests.

## Limits and review still required
Self-review, not independent visual or accessibility certification. No exhaustive keyboard/screen-reader test, real-device test, full print-pagination review, legal review or independent original resume/slide verification. Browser screenshots are separate native checks, not the Hallmark upstream render suite; upstream helpers were not run because the skill execution gate does not permit general host execution. No aggregate Hallmark gate count is claimed. Some mobile document text is necessarily dense; review on an actual phone before approval.

Design is Hallmark Editorial adapted to navy/ivory/sage and privacy-preserving local Chinese font stacks. Retained Gog/policy design is deliberately outside the portfolio restyle. Layout/typography exceptions and source boundaries are recorded in DESIGN.md.

## Recommended preview
Serve this directory from a loopback HTTP server, then review /, /resume/, /talks/ai-enterprise/, /gog/, /privacy/, /terms/ and both RallyPaw language trees. Check 390px and 1280px layouts, keyboard focus, contact links without sending email, and A4 print preview of the complete resume. Public wording and publication were approved on 2026-12-10. Google branding homepage migration has a separate console reload readback. No scopes, OAuth clients, redirect URIs or audience settings were changed.
