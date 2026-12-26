# Chapter 7 - Loading the PDF

**Run:** `python ch07_loading_pdf/07_load_pdf.py`

Now we start the real pipeline. Show this diagram and tick off each step as
you progress through chapters 7 to 11:

```
[7] PDF -> text  ->  [8] chunks  ->  [9] vectors -> vector DB  ->  [10] retrieve  ->  [11] LLM answer
```

## What happens here
`pypdf` opens the PDF and returns the text of each page. We keep the **page
number** because later we can show the user *where* an answer came from.

## Points to mention
- Our sample PDF is a company handbook with made-up policies (`data/podtest_handbook.pdf`).
  Because the policies in it are made up, the LLM can't know the answers by itself.
- **To use your own PDF:** drop it in `data/` and change the file name in `PDF_PATH`.
- Scanned PDFs (photos of paper) contain no text. They need OCR, which is outside this course.

## What exactly is done in this chapter
The script `07_load_pdf.py`:
1. Opens `data/podtest_handbook.pdf` with `PdfReader`.
2. Loops over the pages and extracts the text of each with `page.extract_text()`.
3. Stores each page as `{"page": number, "text": ...}` and prints a preview plus the total character count.

The output is a list of long page texts. They are still too big and too mixed to search well.

## How it connects
- **Previous chapter (6 - Cosine similarity):** we learned how to compare pieces of text by meaning. To use that on a PDF, we first need the PDF's text.
- **Next chapter (8 - Chunking):** a whole page contains many topics. The next step is to cut each page into small chunks so that each vector represents one idea.
