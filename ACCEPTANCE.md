# Portfolio acceptance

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
