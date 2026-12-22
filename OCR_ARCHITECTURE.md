# Architecture

index.html has two JavaScript sections: ocr-core (pure parser/validator functions) and ocr-ui (browser interface, file queue, rendering and OCR orchestration).

1. Validate file signature, MIME when provided, and size.
2. Decode image or render PDF page with PDF.js. Limit dimensions and page count.
3. Run original image Tesseract OCR. Compute brightness, standard deviation (contrast), and edge estimate.
4. Rank document profiles using independent label/heading signals and valid TD3 structure. Manual profile overrides auto detection. Ambiguous classification returns Unknown.
5. Run alternate grayscale / histogram contrast stretch pass for structured or unresolved documents.
6. Extract text only when supported by label matches, NRIC-shaped candidates, or valid TD3 MRZ. Conflicting candidates are not silently selected. For critical fields require two supporting OCR passes and mean page OCR confidence >=0.8. Other fields require >=0.65. Confidence is not a calibrated field probability.
7. Render review fields, candidates and source evidence. A manually saved correction is stored separately; it does not erase the original or automatically mark a field verified.
8. Export JSON / CSV locally. Keep PDF page results separate. No image binary is included in JSON.
9. Terminate OCR worker after the batch and revoke image object URLs on removal/reset.

To add a profile, edit the profiles and aliases in ocr-core, specify critical fields and add parser tests. The existing V33 contracts have been adapted to browser-local result objects rather than HTTP responses. Classification and aggregate confidence are null when uncalibrated. See README and validation report for scope.
