# Code map

Made by plainflow's code_map.py. Rebuild it instead of editing it; only the `what:` lines are
written by hand (a plain description of a file or folder) and they are kept on each rebuild.

Updated: 2026-12-25 16:58
Files read: 7 (JavaScript 3, HTML 3, CSS 1)

## Most used
- acerto.js (used by 3)
- estilo.css (used by 1)
- tela.js (used by 1)

## Folders
- ./ (5 files: CSS 1, HTML 1, JavaScript 3)
- drafts/tela-do-resultado/ (2 files: HTML 2)

## Files
### acerto.js
defines: toCents, shares, settle
used by: acerto.test.js, index.html, tela.js

### acerto.test.js
uses: acerto.js (settle, shares, toCents)
outside packages: node:assert, node:test

### drafts/tela-do-resultado/a.html

### drafts/tela-do-resultado/b.html

### estilo.css
used by: index.html

### index.html
uses: acerto.js [script]; estilo.css [style]; tela.js [script]

### tela.js
defines: moves, summary, field, showPeople, showResult, money
uses: acerto.js (settle, toCents)
used by: index.html
