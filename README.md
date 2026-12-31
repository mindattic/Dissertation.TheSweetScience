# The Sweet Science

*A Mathematical Definition of Good Boxing and Its Measurement by Motion Capture*

**Author:** MindAttic.
**Status:** Complete text, not peer reviewed. 9,460 words of body text across six chapters (11,008 with the front matter and Appendices A and B; the reference list is not counted; counted 31 December 2026). Citations are APA 7, with verification levels in Appendix B.

## Thesis in one paragraph

Perfect boxing, in the sense of a technique that is best at everything, does not exist: speed, warning, balance, cover and recovery compete, and the best mixture of punches depends on the opponent. The parts can still be measured. In motion capture of 129 punches the hips turn fastest about 90 to 100 ms before the fist is fastest and the chest about 50 ms before; how fast the trunk turns goes with the speed of the fist, and how early it turns does not.

## Read it

- **Online:** https://mindattic.github.io/Dissertation.TheSweetScience/ (whole text, and PDF, Word, EPUB and Markdown downloads)
- **By chapter:** `chapters/`

| File | Contents |
|---|---|
| `00-front-matter.md` | Abstract, authorship and method, terms |
| `01-introduction.md` | Chapter 1: Introduction |
| `02-literature.md` | Chapter 2: What Has Been Measured |
| `03-mathematics.md` | Chapter 3: The Mathematics of Good Boxing |
| `04-motion-capture.md` | Chapter 4: Punches in Motion Capture |
| `05-discussion.md` | Chapter 5: Discussion |
| `06-conclusion.md` | Chapter 6: Conclusion |
| `80-references.md` | References |
| `85-appendix-data-availability.md` | Appendix A: Data and Code Availability |
| `90-appendix-verification-ledger.md` | Appendix B: Source Verification Ledger |

`data/hooks.md` collects what is known of the hook: angles, turns, feet and order, each marked measured or estimated.

## Verification

Citations are APA 7. No source is cited as checked unless it was read at the level recorded in Appendix B; `references/` holds the notes and the list of works that could not be opened. The motion-capture recordings are not in this repo; Appendix A says who holds them.

## Working on it

```powershell
powershell -File scripts\export.ps1 -Publish
powershell -File ..\Dissertation.Tools\scripts\Measure-Words.ps1 -ProjectRoot .
```

Edit the chapters, never an export.

## License

This repo has no LICENSE file. All rights reserved.
