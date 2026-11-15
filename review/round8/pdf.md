# Round 8: proposal PDF v2.3.0 (6 November 2026)

SHA-256 (identical in ./, out/, repo/proposal/): `4836cabd3a3034e197a8a5cef521f4b42de03b997766379a18caa99caed791a4` · 2 pages, A4.

Combined strict count (whitespace + hyphen + slash split): **486 / 490 cap** (was 597).
- Ten answers 424 strict (395 whitespace); subtitle 12; story label + cards 40; ribbon 10. Whitespace total 457.
- mkpdf_v2.py now raises SystemExit if combined strict > 490; footer states the combined figure. Strip month initials (N D J...) not counted (stated in footer).

Changes: date → 6 Nov 2026; version v2.3.0; subtitle 12 words; cards figures + short labels, flag "Over item limit", "Insurer by 27 Nov", "£6,458.99 claim · 4 approvals"; ribbon drops "Files stay on your NAS"; Q4/Q9 Quick pack (letter + fingerprinted evidence index + incident record, 4 approvals, copies optional); Q6 adds get-user-dir, drops create-album-condition and audio-transcription, agents shortened to expert names; Q7 inputs/approvals (reads free, UGOS asks per write)/run budget/failures; Q8 pending starts with photo-search value format, scorer stated without counts ("every scorer check passes") since scorer is being changed by another worker; Q10 adds laptop-identity caveat; Q2 verbatim; Q5 trimmed; "proof it was still at home" removed. Card height reduced 154→124. Both pages viewed: no overflow, contrast OK.

```
  24   25  1. One sentence: what does the Skill do?
  37   38  2. Who is the target user and problem?
  29   30  3. What is your proposed solution?
  50   51  4. What is the core user flow?
  42   44  5. What substantive difference does it offer compared with existing tools or conventional AI?
  50   69  6. Which UGREEN AI NAS capabilities are used, and at which step?
  49   50  7. What was your technical approach?
  37   39  8. What is the current development status?
  44   44  9. What is your final validation plan?
  33   34  10. Are there any known limitations?
answers 395 424
  12   12  Header subtitle
  40   40  Story cards
  10   10  Trust ribbon
TOTAL counted 457 strict 486 with headings 538
CAP 490: OK
```
