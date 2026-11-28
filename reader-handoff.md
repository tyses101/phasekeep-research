# Interactive reader: scope and educational writing handoff

Snapshot: 28 November 2026. The unified reader is the primary public entry point. Its contemporary Start Here is Discover; the historical Start Here remains inside Edition 03. Both editions and frozen releases are preserved byte for byte. Edition 04 retains its original draft wording as a preserved snapshot.

## Implemented

- Discover, Learn, Explore, Investigate and Library in one offline-capable reader.
- Twelve learning levels mapped to real chapters; partial levels labeled explicitly.
- Search across full chapter text, evidence-label mention filtering and bookmark filtering.
- Chapter completion, bookmarks, theme, font size and reading position stored locally, with no accounts or analytics.
- Previous/next, continuous reading, legacy deep links, contextual headings and reviewed concept links.
- Ideal analytic polarization and balanced Mach–Zehnder labs, with text explanations, equations, control limits and reset behavior. Interference animation is opt-in, pauses on leaving the lab, and is disabled under reduced-motion preferences.
- A geometric-computation checkpoint with explicit council-source and verification gaps.

## Reproduce the build

Requires standard-library Python 3 and Node.js for numerical UI tests. No framework or package installation is needed.

```
python -I tools/build_development_site.py
python -I tools/build_reader.py
python -I tools/build_research_index.py
python -I tools/build_development_site.py --check
python -I tools/check_interactive_reader.py
node tools/test_reader_labs.cjs
```

The HTML shell, design tokens, UI behavior and labs live in `assets/reader/`. The existing chapter extractor still owns chapter content and namespaced anchors. `tools/reader_ui.py` renders the shell. `reader-content-map.json` is generated; edit `assets/reader/pathway.json` to change the pathway, then rebuild. Scientific equations live in the shared, directly tested `lab-math.js` module.

Evidence filters find mentions of labels, not whole-chapter classifications. Search includes the terminology register and all chapters; it is not a standalone curated glossary database. Contextual relationships are editorially selected, not automatically inferred.

## Claude writing handoff

See `assets/reader/pathway.json` for a gap per level and `reader-content-map.json` for all source paths. Priorities:

1. Atomic structure prerequisites: selection rules, rotating frames and coherent control.
2. Dark subspaces: rank/nullity, projectors, and driven versus dissipative mechanisms.
3. Berry phase and holonomy: a beginner chapter before the technical checkpoint.
4. Dynamic encodings: Grassmannians, endpoint frames, gauge dependence and open paths.
5. Recoverability: flagged channels, unresolved Kraus operators and untouched entangled references.
6. DDQT: explain provisional NEO/NIO against the historical definition without retroactive renaming.

New lessons should live outside the frozen editions until separately authorized. Use established physics first, followed by PhaseKeep terminology. Preserve original evidence labels and corrections.

## Deferred features and research

Bloch-sphere, Tetragon, entanglement, dark-state, holonomy and open-path laboratories are future work. DDQT performance widgets require validated benchmark data. Citation previews, a larger relationship graph, cross-device sync, and dedicated glossary-entry search are not implemented. Progress is per browser and origin, so GitHub Pages and ChatGPT Site do not share it; browser storage restrictions can prevent persistence. Offline external references and downloads require internet access.

No new scientific simulations, architecture redesign, formal release or DOI are part of this update. The exact original council appendix is missing; the hand derivation has not been independently numerically verified. The SEP/COMB/B0 comparison remains PROPOSED / NOT EXECUTED. Hardware feasibility and performance advantages remain open.
