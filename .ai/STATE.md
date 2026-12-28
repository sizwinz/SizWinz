# Profile README state

## Objective and status
Complete: live Discord presence, setup labels removed, compact setup padding, and four independently collapsible profile sections. Published to main.

## Verified work
- `scripts/build_profile_extras.py` retains the setup illustration with no visible device labels.
- `README.md` and `scripts/make_readme.py` embed the hosted Discord SVG using layout=readme at 744px, dark/light themes, display name, and the supplied idle message. Native renderer has a chamfered frame, activity grid, decorations, and artwork fallbacks.
- The service returned HTTP 200 / image/svg+xml for this Discord ID. Both themes were visually checked locally, including current Spotify activity.
- Three focused regressions cover absent setup labels, compact bottom padding, and independent disclosure sections. Each was observed failing before its respective change. All 12 tests pass.
- Setup panel reduced from 304px to 272px height; artwork dimensions retained and bottom padding reduced from 46px to 14px.
- Bio, setup/current activity, tech stack, and quotes now expand independently; existing biography preserved.
- GitHub rendering checked for the live Discord activity and all four disclosure rows. Graphics validation passed on implementation commit `977f212` (run `40472081738`).

## Decisions and limitations
- Use the existing hosted endpoint; no service repository edits or deployment required.
- The presence card fetches current Lanyard data on request; GitHub image caching may delay displayed changes. It is not a continuously updating stream.
- The canonical live-profile checkout is `D:/Projects/Portfolio/SizWinz`, remote `sizwinz/SizWinz`, branch `main`. The Testing checkout is the earlier design workspace.

## Next action
No remaining implementation tasks. For profile copy edits, update both README.md and scripts/make_readme.py; run python scripts/make_readme.py and the existing regeneration check.

## Native Discord renderer update
- Service source: D:/Projects/Contributions/lanyard-profile-readme; GitHub sizwinz/lanyard-profile-readme. Native layout deployed and dark/light production endpoints checked.
- Activity artwork uses Discord media proxy to preserve encoded external paths; real Arrival poster and Minecraft artwork verified locally.
- Profile tests: all 12 pass before publishing the new URL. Hosted graphics validation passed on d897862 (run 40496670617). Final GitHub rendering checked with real Arrival poster, decoration, server tag, and progress; both setup and Discord cards centered in their section.

## DS Labs footer logo
- Replaced the DS text placeholder with the supplied D:/Pictures/Logos/dslabs.svg monogram in both themed footer cards.
- Stored the two complete silhouette paths in source/dslabs.svg, omitting repeated grayscale trace layers and editor transforms; cropped viewBox and 26px icon match the neighboring buttons.
- Regression test was observed failing before implementation; all 13 tests now pass. README regeneration and diff whitespace checks pass.
- Browser visual inspection was blocked because file URLs are not allowed. Rendered visual review remains unverified.
- Changes are local and uncommitted. Next action: review the generated link-dslabs-dark.svg and link-dslabs-light.svg, then publish when authorized.

## Project selection refresh - December 9
- Implemented requested rows: PocketMC / MSM / SoundShift; FolderPainter / StudySage / ServerPulse; WatchMark / PocketMC Linux & macOS / SkyBlock Extractor; centered compact SkillWise / Campus Assistant, then More repositories and existing hackathons.
- Updated composed connector routes, independent card crops, README generator, and dark/light assets together. Existing biography and unrelated uncommitted DS Labs generator fix preserved.
- Added FolderPainter screenshot and SoundShift logo from their local repositories. SoundShift uses a brand cover; StudySage artwork is fitted without cutting off its logo. Correct stack labels on new cards.
- One row-order regression was confirmed failing before implementation; all 14 tests pass. Image references and repeat regeneration verified. Both themed project previews inspected through local rasterization. Browser helper remains unavailable.
- Work is local, not committed or published. Next action: review .preview-projects-dark.png and .preview-projects-light.png, then publish if requested.

## Publication - December 9
- User approved the layout and requested commit/push. Included the pending DS Labs generator regression fix so regeneration retains the already-published logo.
- Pre-publication: all 14 tests pass, README regeneration produces no changes, staged diff checks pass, and origin/main matches the local base.
- Local visual review is complete for both project themes. Publishing these verified changes to origin/main; hosted CI result must be checked after push.

## Generated banner replacements - December 9
- Created square SoundShift and landscape FolderPainter covers with built-in imagegen using existing cover style references and the actual project branding. FolderPainter also used its real screenshot as a reference.
- Saved selected full-resolution outputs in assets/project-art/soundshift.png and assets/project-art/folderpainter.png. Updated delivery thumbnails/manifest and rebuilt both themes of composed sections and independent cards.
- Removed the SoundShift vector placeholder rendering; both new covers now use the standard full-size PNG embedding path. Existing links, ordering, stars, frames and compact rows retained.
- Exactly one new regression test was observed failing before implementation; all 15 tests now pass. Deterministic regeneration and whitespace checks pass. Both banners and their themed card renders were visually inspected.
- Changes are local, uncommitted and not pushed. Next action: publish the banner replacement when requested.
- Publication authorized by the user: use the generated banners on the GitHub profile. All 15 tests pass; synchronized the latest automated metrics before committing. Publishing the themed banner assets and generator integration to origin/main.

## SoundShift and FolderPainter swap - December 28
- Swapped `FolderPainter` into the top square `main` row (position 3, alongside PocketMC and MSM) and `SoundShift` into the bottom landscape `gallery` row (position 1, alongside StudySage and ServerPulse, labeled `Rust · Tauri · React`).
- Replaced `assets/project-art/folderpainter.png` with the user-approved `1254x1254` square poster composed from the transparent `FolderPainter/docs/logo.png` and Inter typography (warm peach/apricot waves, floating pastel folders, `Color • Customize • Organize` pill).
- Replaced `assets/project-art/soundshift.png` with the `1344x756` 16:9 landscape poster (`SoundShift` logo/title/pill on the left, unclipped Spotify/YouTube Music transfer mockup on the right over mint/ice-blue ribbons).
- Added `source/feature-folderpainter-{dark,light}.svg` and `source/gallery-soundshift-{dark,light}.svg`; updated `scripts/build_composed.py`, `scripts/build_cards.py`, `scripts/make_readme.py`, `README.md`, `PROJECT-ARTWORK.md`, and `tests/test_readme_layout.py`.
- Synced `scripts/make_readme.py` with commit `0ad650d`'s bio-image removal (`---`) so `python scripts/make_readme.py` reproduces `README.md` without reverting that commit.
- Note: `desktop.ini` remains untracked as before.
- Tests and checks: row-order test `test_requested_project_rows` was observed failing before implementation; all 15 tests pass after rebuilding. XML parsing passed for 54 asset SVGs + 6 composed SVGs, and all 60 README image refs exist. Dark and light previews (`.preview-projects-dark.png`, `.preview-projects-light.png`) were rendered via headless Chrome and visually inspected.
- CI caveat: `cairosvg` is not installed in the local Python environments, so CI's `cairosvg.svg2png` rasterization check has not been run locally.
- Changes are local, uncommitted, and not pushed. Next action: user reviews the swapped previews and confirms commit/push to `origin/main`.
