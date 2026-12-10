# Simon Huang personal portfolio and app information

## Personal portfolio (approved 2026-12-10)

The site contains a personal consulting portfolio at `/`, the original
Gog app information at `/gog/`, a printable web resume at `/resume/`, and a
lightweight talk brief at `/talks/ai-enterprise/`. The owner approved publication
of this content and the repository description on 2026-12-10.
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

Website publication is approved. On 2026-12-10, the Google Auth Platform Branding
application homepage was saved as https://simon5530.github.io/gog/ and confirmed
after reloading the console. The application name, privacy policy URL and terms
URL were unchanged. This confirms the saved URL, not brand/scope verification or
a separate published-brand version. Keep the ownership meta tag at root and
retain `/privacy/` and `/terms/`. These root policies describe Gog, not consulting or RallyPaw.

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
