# Interactive reader validation — 28 November 2026

Baseline: main at `795350bf0d1d8cbc3f07d6a16fbd1cc234889b5e`, 44 reader entries, 98 generated development pages. Final: 45 reader chapters, 99 development pages, five primary sections, twelve learning levels and two analytic labs.

## Automated checks

- `python -I tools/build_development_site.py --check`: 99 pages, zero problems.
- `python -I tools/check_interactive_reader.py`: 102 HTML pages checked (99 development pages plus reader, index and research index); zero broken internal links/anchors or duplicate IDs. Legacy reader anchors retained. All 158 tracked files in the Edition 03, Edition 04, releases and archived-reader preservation set are byte-identical to baseline.
- Rebuilding development pages, the reader, its content map and research index produces identical SHA-256 hashes for all 102 generated outputs.
- `node tools/test_reader_labs.cjs`: polarization alignment, orthogonality, 45-degree case, intensity scaling, field normalization and exchange symmetry; MZI limiting cases, independent complex-amplitude cross-check and 361-point probability normalization all pass.
- `node --check` for UI and laboratory scripts, and `git diff --check`, pass.

## Actual browser checks

The local static site was inspected in the in-app browser at desktop 1440×1000 and mobile 390×844, plus the default narrow view. Before and after screenshots were inspected in the session. No page-level horizontal overflow was observed on the tested mobile pathway, lab or continuous reader.

Verified: five-section navigation; twelve pathway steps; search; evidence and bookmark filters including no-result feedback; previous/next and chapter links; expandable technical detail; light/dark themes; adjustable text size; bookmarks and completion retained after reload; all 45 chapters in continuous and JavaScript-disabled modes; numerical slider output; reset and pause; reduced-motion disabling of animation; no browser console errors during these checks.

Mobile navigation was changed to a disclosure drawer. Native pointer navigation away from and back to the reading chapter restored the exact tested position (2401 pixels). Some automated locator clicks scroll a sticky control into view before clicking; those clicks change the reading position themselves and are not used as the pointer-resume acceptance test. Reading offsets are stored per browser and can naturally shift after text size, layout or content changes. This is functional accessibility testing, not a formal WCAG audit or exhaustive screen-reader/device certification.

## Scientific and publication limits

No new physical simulations or independent research reproduction were run. The laboratories evaluate established analytic teaching models only. The geometric council derivation remains reported, with limited algebraic consistency discussion; the original detailed council appendix is still missing. The SEP/COMB/B0 benchmark remains proposed and unexecuted. No formal research release or DOI is created.

QDE is now explicitly a historical descriptive framework at the owner's direction. Its identifier and original definition survive. Holonomic computation is an established foundation for DDQT-NIO; Grassmannians describe subspace trajectories. These statements do not equate QDE with either mathematical concept or establish a PhaseKeep advantage.

See `reader-handoff.md` for deferred educational features and source ownership. Live publication and merge identifiers are reported in the completion message after deployment verification; this document records the reproducible pre-publication checks.
