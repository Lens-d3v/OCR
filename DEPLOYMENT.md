# Static deployment guide

All assets are relative to index.html so this package works in a GitHub project subdirectory, e.g. /NeuroOCR/, as well as at localhost or a static hosting root. Deploy all files and preserve paths. A preinstalled HTTP server (e.g. Laragon) is sufficient for local usage. Use a modern browser with WebAssembly, Web Workers, canvas and JS modules support. No build command or backend environment variables.

Recommended MIME types if your custom web server needs them:
- .html: text/html
- .js / .mjs: application/javascript
- .wasm: application/wasm
- .gz: application/octet-stream (serve the gzip file as bytes; do not set Content-Encoding: gzip for the traineddata file)

GitHub Pages handles static hosting. Pages cannot run Python or a traditional backend API, which is why this edition processes locally. Use an HTTPS URL for reliable clipboard access. If OCR does not start, confirm assets/tesseract/worker.min.js and assets/lang/eng.traineddata.gz are accessible under your Pages URL without a 404. A public repo is not a suitable place for actual identity documents or exported OCR results.
