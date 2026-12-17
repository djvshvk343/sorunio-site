# PhotoSSD website update — 2026-12-17

## Evidence and release state

- App source: `../PhotoSSD`, commit `5f1f65a`, version 1.3 build 18. Reviewed ContentView.swift, PhonePhotoBackupView.swift, PaidSaveCoordinator.swift and backup/folder/restore implementation.
- Official site source: djvshvk343/sorunio-site main, not the retired GitHub Pages copy. Existing public page was focused only on viewing Mac Photos libraries and had no backup, requirements, pricing or FAQ sections.
- Apple live Lookup API, US: version 1.3, price 0, minimum OS 17.0, currentVersionReleaseDate 2026-12-17T06:54:20Z. Full response saved alongside this report. This establishes public availability in the US, separately from the user's report of review approval.
- Apple web search cache initially showed 1.2.1; replaced as release evidence by the live API result.
- Japan Lookup returned resultCount 0. Do not infer global availability or a specific cause from that result.
- App Store Connect requires sign-in in the accessible browser; internal review/release controls were not changed.
- Shared operating-note lookup through Drive failed because the connector requires a link_id that was not supplied by the available connection. No Drive records were claimed updated.

## Changed

- Shared studio home PhotoSSD card and product metadata now describe device backup, normal folders and read-only Mac library browsing.
- Product page adds confirmed 1.3 features, backup/browse steps, requirements, pricing, storefront caveat, nine interface languages and eight FAQ answers.
- Both support routes explain permissions, iCloud access, writable space, interruptions, reminders, restore caveats and Recently Deleted.
- Inherited Mac-library guides distinguish their scope from the expanded app and use the current browse entry point.
- Obsolete screen gallery, hero screenshots and old feature reels are no longer displayed as current UI. New original SVG is explicitly an illustration. Existing colors, fonts, headline, layout conventions and social destinations are retained. Current real-device screenshots remain pending.
- Existing privacy policy already covers backup and support; no substantive legal changes made.
- Added complete local-link/anchor and release-content validation to the existing deployment build.

## Validation

- python3 build.py: pass.
- python3 verify.py: pass.
- python3 check_photossd.py: pass, 29 generated HTML pages and 399 local links/assets/anchors.
- Repeat build: SHA-256 of every output file identical.
- git diff --check: pass.
- Browser 1280px desktop: hero/diagram and images load, no horizontal overflow.
- Browser 390x844: visual inspection, no horizontal overflow; menu opens/closes and FAQ expands with answer visible.
- Browser 320x740: product and support have no horizontal overflow; support link navigates correctly; support visual inspection after reload passes.
- Browser console on support: no captured errors.
- Live HTTP checks: App Store destination, product, support and privacy URLs all return 200. App Store generic URL redirects to the US listing in this test environment; it is not proof of Japan availability.
- No app binary was modified, submitted or released. Tests cover responsive browser layouts, not physical phone Safari.

## Publication

The user explicitly approved production publication in chat. Commit 7ce8ad1 was fast-forwarded to main; GitHub Actions build and checks passed. Official product and support pages returned the new content. Browser reload confirmed the 1.3 headings and loaded images at 390px with no horizontal overflow.

A returning browser initially retained the old stylesheet. Added a content hash to generated studio stylesheet URLs to invalidate that cache reliably. This follow-up is verified with the same build and local-link checks before publication. The original review-branch PR could not be created because the GitHub connector returned 403; the approved update was pushed normally to main instead. No forced push or history rewrite was used.

Deployment run: https://github.com/djvshvk343/sorunio-site/actions/runs/49997715787
