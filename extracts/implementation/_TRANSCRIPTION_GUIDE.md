# Transcription guide — technical standards, guidelines, Dutch law

Rules for all new text versions in this repo. The text must be exact, so that a later version can be compared with it.

## Which documents

| Kind | Folder | How much |
|---|---|---|
| Technical standard or delegated act under the PSR or PSD3, draft and final | here | the articles and annexes; recitals if they matter |
| Guidelines of the EBA | here | the numbered paragraphs |
| The two acts from the Official Journal, and corrections | [`../adopted/`](../adopted/) | whole text |
| Dutch act, decree or bill | `../transposition-nl/` (new folder) | the articles that carry out PSD3 or the PSR, in Dutch |
| Opinions, reports, letters, speeches | — | register only |

## File names

`<TYPE>-<year>-<number>_<topic>-art<NN>_draft.md` or `_final.md`, with the article of the PSR or PSD3 it is based on, for example
`EBA-CP-2027-10_safeguarding-psd3-art9_draft.md`.

## Making a text version

1. **Official Journal:** get the XHTML from Cellar, `http://publications.europa.eu/resource/celex/<CELEX>`, with the headers
   `Accept: application/xhtml+xml` and `Accept-Language: eng`. No WAF. Get the PDF for `sources/` as well.
2. Run the script from the root of the repo:

   ```bash
   python3 -I .claude/skills/transcribe-council-extract/oj_extract.py <file.html> --list
   python3 -I .claude/skills/transcribe-council-extract/oj_extract.py <file.html> --articles 1-7 --recitals --annexes > /tmp/out.md
   ```

   A range stops at a number that does not exist or has a letter: give those articles one by one.
3. **EBA papers** exist only as PDF: `pdftotext`, then split on the article or paragraph numbers. Check headings and tables by eye against the PDF.
4. Add the header of the other files: title, source, status, hosted file, coverage, link to the analysis.
5. Compare the words of the source with the words of the result, in both directions; nothing may be missing or extra.
6. Run `linkcheck.py`. It must end with "0 broken".

## Faithfulness

- Copy the text word for word, with the document's **own** numbering. **Keep errors in the source.**
- Leave out only page headers, page numbers and footnotes; say so in the header.
- A correction goes into a separate corrigenda file, not into the act.
