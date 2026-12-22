# NeuroOCR V33 — initial implementation
Local document OCR with React and FastAPI. This is a new implementation, not a verified upgrade of V32.2.

## Run with Docker
`docker build -t neuroocr .` then `docker run --rm -p 127.0.0.1:8000:8000 neuroocr`.
Open http://localhost:8000. API documentation: /docs.

## Local development
Install Python 3.11, Node 22 and Tesseract OCR (ensure executable is on PATH).
Run `python -m venv .venv`, activate it, then `pip install -r requirements.txt` and `uvicorn backend.main:app --port 8000`.
In another terminal run `cd frontend`, `npm install`, `npm run dev`. Open the Vite URL.
Set OCR_LANG in the backend process environment (eng by default; eng+msa requires both language packs).
Run `python -m pytest -q` from repository root.

## Design
Two Tesseract passes (original and CLAHE). Profile definitions and label aliases live in backend/profiles.py. Add profile keywords and fields there. NRIC and TD3 structural validators are in backend/validators.py. Critical fields require agreement across passes; competing values return null. OCR confidence uses page-level mean and is not calibrated field accuracy. Manual corrections are separate from original OCR values and do not clear review automatically. PDF pages are processed independently. Batch queue runs sequentially in the browser.

## Limitations
No original V32.2 source or fixtures were supplied. This initial implementation does not satisfy every requirement in the 86-section specification. Label-based extraction is limited; unlabeled layouts, tables, checkboxes, handwriting, focused crops, perspective correction, country-code registry validation, PaddleOCR, vision verification, calibrated confidence and full regression/stress testing are not implemented. Frontend build and Docker deployment are not verified here. Do not use for production identity decisions without further testing and security controls.
