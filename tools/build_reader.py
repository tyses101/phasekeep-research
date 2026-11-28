"""Build the offline reader. Never rewrites any source.

Contents, in order:
  1. Edition 03, Revision H (frozen): chapters taken unchanged from library/ HTML.
  2. Edition 04 (working draft): chapters from library-edition-04/ HTML.
  3. The whole story: the development site's one-page overview (development/phasekeep-from-the-beginning.html).
Chapter, anchor and figure IDs are namespaced so the combined book has no collisions; existing Edition 03 anchors
(#<chapter-stem> and #<chapter-stem>--<id>) are unchanged. The previous frozen-only reader is kept as reader-rev-h.html.
"""
from pathlib import Path
import html
import posixpath
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'library'
ED4 = ROOT / 'library-edition-04'
STORY = 'phasekeep-from-the-beginning.html'
GITHUB = 'https://github.com/tyses101/phasekeep-research/blob/main/'
CARD = r'<a class="card" href="([^"]+)">.*?<b>(.*?)</b>'

# (group label, base folder, [(file, title)], markdown path for "Markdown on GitHub", note shown at top of chapter)
groups = [('Edition 03 · Revision H (frozen)', 'library',
           re.findall(CARD, (LIB / 'index.html').read_text(encoding='utf-8')), 'library/markdown', None)]
if (ED4 / 'index.html').exists():
    groups.append(('Edition 04 · preserved snapshot', 'library-edition-04',
                   re.findall(CARD, (ED4 / 'index.html').read_text(encoding='utf-8')), 'library-edition-04/markdown',
                   'Edition 04 · preserved research snapshot as of 28 November 2026 · original draft wording retained'))
if (ROOT / 'development' / STORY).exists():
    groups.append(('The whole story', 'development', [(STORY, 'PhaseKeep from the beginning')], 'docs/development',
                   'Educational overview from the development site · research snapshot as of 28 November 2026'))

groups.append(('Research reference and working records', 'development', [
    ('register-of-terms.html', 'Consolidated terminology and definitions'),
    ('timeline.html', 'Research development timeline'),
    ('negative-results.html', 'Negative results'),
    ('errata.html', 'Corrections and errata'),
    ('open-problems.html', 'Open research questions'),
    ('reproducibility.html', 'Simulation and reproduction resources'),
    ('literature.html', 'References and verification status')], 'docs/development',
    'Current development reference; evidence qualifications and historical corrections retained'))

groups.append(('Post-Edition 04 development', 'development/checkpoints', [('hybrid-atomic-2026-11-28.html', 'Hybrid Atomic Registers and Dynamic Protected Geometry'), ('geometric-computation-2026-11-28.html', 'Geometric Computation and Dynamic Encoding')], 'docs/development/checkpoints', 'Working development; not part of Edition 04. Limited reproduction and reported evidence are distinguished.'))

slug_of = {}
for _, base, items, _, _ in groups:
    for name, _ in items:
        stem = Path(name).stem
        assert stem not in slug_of.values(), f'duplicate chapter id {stem}'
        slug_of[posixpath.join(base, name)] = stem

sections, options, number = [], [], 0
for label, base, items, md_dir, note in groups:
    opts = []
    for name, title in items:
        slug = slug_of[posixpath.join(base, name)]
        text = (ROOT / base / name).read_text(encoding='utf-8')
        body = re.search(r'<main[^>]*>(.*?)</main>', text, re.S).group(1)
        body = re.sub(r'<div class="nav">.*?</div>', '', body, flags=re.S)
        # Namespace all IDs, including inline SVG references, across the combined book.
        body = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{slug}--{m[1]}"', body)
        body = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{slug}--{m[1]})', body)

        def link(match, base=base, slug=slug):
            target = html.unescape(match[1]); parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith('mailto:'):
                return match[0]
            if not parsed.path and parsed.fragment:
                return f'href="#{slug}--{html.escape(parsed.fragment, quote=True)}"'
            path = posixpath.normpath(posixpath.join(base, parsed.path))
            if path in slug_of:
                anchor = slug_of[path] + ('--' + parsed.fragment if parsed.fragment else '')
                return f'href="#{html.escape(anchor, quote=True)}"'
            return f'href="{html.escape(path + ("#" + parsed.fragment if parsed.fragment else ""), quote=True)}"'
        body = re.sub(r'href="([^"]+)"', link, body)
        md = f'{GITHUB}{md_dir}/{slug}.md'
        sources = f'<p class="source-links"><a href="{base}/{name}">Original HTML</a> · <a href="{md}">Markdown on GitHub</a></p>'
        banner = f'<p class="edition-note">{html.escape(note)}</p>' if note else ''
        sections.append(f'<section class="chapter" id="{slug}" data-title="{html.escape(html.unescape(title), quote=True)}">{sources}{banner}{body}</section>')
        opts.append(f'<option value="{slug}">{number + 1}. {title}</option>')
        number += 1
    options.append(f'<optgroup label="{html.escape(label, quote=True)}">' + ''.join(opts) + '</optgroup>')

style = re.search(r'<style>(.*?)</style>', (LIB / 'index.html').read_text(encoding='utf-8'), re.S).group(1)
import importlib.util
spec = importlib.util.spec_from_file_location('reader_ui', ROOT / 'tools' / 'reader_ui.py')
ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui)
page = ui.render(ROOT, groups, sections, options, style)
(ROOT / 'reader.html').write_text(page, encoding='utf-8', newline='\n')
print(f'Built reader.html from {number} chapters in {len(groups)} groups (frozen chapters unchanged).')
