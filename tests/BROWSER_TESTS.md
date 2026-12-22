# Manual browser smoke tests

Serve the package using Laragon or any HTTP static server (not file://). Chrome or Edge recommended.

1. Open the home page, check that every profile is visible in selector.
2. Click Try invoice sample. Start OCR. Expect Invoice classification and Total 106.00.
3. Rotate, zoom and fit preview. Download JSON and CSV; verify the printed value remains intact.
4. Edit Total, click Save correction, verify original value retained in JSON.
5. Clear all. Confirm queue and preview reset.
6. Upload an invalid file renamed .png: expect unsupported signature error.
7. Upload a two-page PDF with invoices. Select Auto Detect and default English + Bahasa Malaysia. Process and navigate pages. Ensure different values remain associated with the correct pages.
8. Export all JSON, check that it contains the two distinct page results.
9. Check on a 390px-wide phone viewport for horizontal page overflow.
10. Try intentionally conflicting or difficult NRIC images. Verify unresolved fields are blank and candidates/reasons visible. The automated parser tests cover conflicts; real-world identity image accuracy remains unmeasured.
