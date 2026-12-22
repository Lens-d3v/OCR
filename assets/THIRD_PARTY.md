# Bundled third-party runtime assets

- Tesseract.js 6.0.1: https://github.com/naptha/tesseract.js — Apache 2.0, see tesseract/LICENSE.md.
- tesseract.js-core 6.0.0: https://github.com/naptha/tesseract.js-core — Apache 2.0, see core/LICENSE. Includes both SIMD and non-SIMD LSTM WASM variants.
- English and Malay traineddata: @tesseract.js-data/eng and @tesseract.js-data/msa version 1.0.0, 4.0.0_best_int models; https://github.com/tesseract-ocr/tessdata_best (Apache 2.0).
- PDF.js (pdfjs-dist) 4.10.38: https://github.com/mozilla/pdf.js — Apache 2.0, see pdf/LICENSE.

Assets downloaded from their pinned npm distribution via jsDelivr. They are bundled to avoid external runtime CDN requests and to make the application portable. Review licences and dependency updates before wider distribution.
