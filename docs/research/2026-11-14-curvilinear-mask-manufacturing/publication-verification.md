# Publication verification

- Date: 2026-11-14.
- Article: `/curvilinear-mask-manufacturing-opc-multigon.html`.
- Added a new post; existing articles and URLs remain intact.
- Seven original-source figures copied with their original hashes, captions, source locations and copyright records. No new technical illustrations generated.
- Converted VSB timing, cubic Bézier, PWL chord-error and EPE sensitivity notation to LaTeX. Defined indices, coordinate conventions, units and approximation conditions in the article.
- Used native Kramdown `$$...$$` inline mathematics because single-dollar notation allowed Markdown to turn subscripts in adjacent inline formulas into emphasis. Kramdown emits protected `\(...\)` inline math and `\[...\]` display math for MathJax.
- Production Jekyll build and `scripts/check_site.rb` passed. The complete site has 16 posts after publication preparation.
- Actual Chromium/MathJax rendering verified 37 formulas, including 3 display equations; no math or page errors, no unprocessed TeX, all 7 figures decoded.
- Desktop 1440px and mobile 390px/320px have no page overflow; three display equations remain readable at each size. Full report is in `local-render-validation.json`.
- Image rights remain with the identified owners; no open license was inferred from public availability.
