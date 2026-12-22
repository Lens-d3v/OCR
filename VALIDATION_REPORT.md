# Final validation report — V33 HTML Edition

Date: 22 December 2026. Test environment: Node.js 24.24.0 (developer-only parser tests), Chromium 131.0.6778.0, local HTTP static server, bundled Tesseract.js 6.0.1 and PDF.js 4.10.38.

## Executed
- 15 parser test groups passed; included 10,000 generated valid NRIC inputs, invalid dates and lengths, constrained OCR repair, conflicting readings, two-pass agreement, single-pass rejection, valid and corrupted TD3 checksum, international detection, manual override, unknown profile, synthetic invoice, PNL, unrelated numeric text, and JSON schema check.
- Inline script syntax checks passed.
- Bundled English/Malay gzip model archives passed gzip integrity check.
- Browser synthetic invoice: actual image OCR with bundled English engine; two passes, Invoice classification, printed Total 106.00 extracted exactly; JSON download and content verified. Preview rotate, clear queue, and 390px mobile viewport width verified.
- Browser two-page synthetic PDF: tested at a repository subpath /neuroocr/ with default English + Malay model. Actual per-page OCR extracted totals 100.00 and 200.00 exactly. PDF preview/page count/navigation, invalid file signature rejection, preserved original field and separate manual correction, CSV download and batch JSON download passed. Unprinted optional fields correctly remained Review Required.

## Scope and remaining tests
Only synthetic documents and deterministic parser tests were used. These results are not real-world production accuracy measurements, nor are they equivalent to the legacy 1.15-million NRIC and global TD3 regression suites. Legacy V32.2 fixtures were not present in the previous V33 archive. Actual identity card / passport image extraction, complex PDF layout, image degradation robustness, accessibility audit, cancellation across all stages, clipboard permissions across browsers, full security audit, deployment on the user's actual GitHub/Laragon environment and broad field-level accuracy remain unverified. No server API is provided by a static GitHub Pages app.

Recommendation: suitable for browser-based OCR evaluation and manually reviewed transcription; not yet certified production identity verification or financial decision-making.
