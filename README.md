# NeuroOCR V33 — HTML Edition

A browser-based document OCR workspace for GitHub Pages or Laragon. This is a static conversion of the earlier NeuroOCR V33 FastAPI/React application. No backend, Python, Node.js installation, database, API key, build command or external OCR service is required.

## Open using GitHub Pages

1. Extract this ZIP. The root must contain `index.html`, `assets/` and `.nojekyll`.
2. On GitHub, open or create a repository (e.g. `NeuroOCR`). If using your existing repository, back up the previous source first.
3. Select **Add file → Upload files**. Upload the extracted contents, including the entire assets folder with its original subfolders. Do not upload only the ZIP or only index.html. Commit to the main branch.
4. Open the repository **Settings → Pages**. Under Build and deployment, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then Save.
5. Wait for the Pages deployment. Click **Visit site** in Settings → Pages when available. A typical URL is `https://YOUR-USERNAME.github.io/NeuroOCR/`, but use the URL GitHub provides.
6. Select **Try invoice sample**, then **Start OCR**. The first scan loads the bundled OCR engine and language models; this may take a few seconds or longer on slower devices.

If the repository already has an old Python or Vite GitHub Actions workflow, disable that workflow if it conflicts with branch-based Pages deployment. This ZIP does not need such a workflow.

## Open using Laragon (Windows)

1. Extract the ZIP into `C:\laragon\www\NeuroOCR\`. Your index.html should be directly inside that folder, alongside assets.
2. Open Laragon and click **Start All** (Apache or Nginx is sufficient).
3. Visit `http://localhost/NeuroOCR/` in Chrome, Edge or another modern browser. If Laragon creates an auto virtual host, its local project URL works too.
4. Do not double-click index.html: workers and JavaScript modules require an HTTP(S) origin.

## What's included

- All custom HTML, CSS, profile definitions, parsing, validation and application logic are contained in index.html.
- Bundled Tesseract.js 6.0.1, two WebAssembly engine variants and English / Bahasa Malaysia language models.
- Bundled PDF.js 4.10.38 for rendering PDFs as images for OCR.
- Multiple images and PDF pages; 8 files per queue, 20 MB per file, 20 pages per PDF and 20 megapixels per original image.
- Original and enhanced grayscale OCR passes for structured profiles, fail-closed NRIC conflicts, TD3 MRZ check-digit validation, manual review, per-page text and structured fields, corrections with original value retention, JSON and CSV exports.
- All earlier V33 profile names, plus manual selection and Unknown status for ambiguous auto detection.
- Rotate and zoom preview controls; to correct OCR orientation, rotate the source image externally before uploading (preview rotation does not modify OCR input).
- Responsive desktop and mobile UI.

## Supported profiles

Malaysia MyKad front/back, MyPR, Malaysia Passport, International Passport (TD3), Malaysia Driving Licence, CIDB PPK/SPKK/STB/Certificate, SSM Business Registration/Renewal/Business Profile/Company Profile/Company Information/Document, Invoice, Receipt, Form/Application, Certificate/Licence, General Document, Letter/Memo and Report/Statement.

Profile availability means selectable schemas and keyword/label-based extraction, not guaranteed extraction of every layout. Names and addresses without labels may require manual review. General documents provide transcription rather than invented fields.

## Test (optional, developer only)

Run `node tests/parser-tests.cjs` if Node.js is installed. Node is only needed for optional developer tests, not for using the application. Browser smoke-test procedure and executed results are in FINAL_VALIDATION_REPORT.md.

## Known limitations

This browser edition is not a certified or production-validated identity-verification system. It does not implement a server OCR API, legacy V32.2 test suites (not available), complete ICAO code registry checks, TD1/TD2/MRV parsing, perspective correction, automatic OCR rotation, handwriting or reliable table/checkbox/layout extraction. PDF rendering may differ for unusual fonts or encrypted PDFs, which must be unlocked first. Confidence is the OCR engine's page-level measurement and pass agreement, not calibrated probability or field accuracy. The system does not claim universal 99.99% accuracy.

Read the validation report before relying on the outputs.
