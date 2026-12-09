# TanSan-gog(Personal) public information site

Canonical site: https://simon5530.github.io/

This repository contains only the public static app information, privacy policy
and terms for a personal Gog/OpenClaw integration. It contains no application
backend, OAuth callback endpoint, account data, OAuth client files or tokens.

## Current files and publishing

- `index.html`: app homepage; `privacy/index.html`: privacy policy;
  `terms/index.html`: terms; `style.css`: local stylesheet.
- `.nojekyll`: serve these files directly, without a build tool or dependencies.
- GitHub Pages source: `main` branch, `/` directory, HTTPS.
- `verify_site.py`: dependency-free local checks; run `python3 verify_site.py`.

Google branding URLs are the homepage, `/privacy/` and `/terms/` on the above
origin. Google OAuth branding has accepted and saved the authorized domain
`simon5530.github.io`. Google Search Console has verified this site's ownership
using its issued HTML meta tag. Keep that public meta tag in the homepage after
verification; it is an ownership proof, not an OAuth secret.

Publishing the site does not publish the OAuth application, verify its brand,
verify sensitive scopes, or prove that refresh tokens are free of Testing expiry.
Those require separate Google-side readback.

## RallyPaw subsite — approved publication, 2026-12-09

A separate /rallypaw/ tree prepares the RallyPaw brand homepage, app-specific
privacy policy and support page in English and Traditional Chinese. The existing
root, Google verification meta tag, privacy and terms files are unchanged.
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
