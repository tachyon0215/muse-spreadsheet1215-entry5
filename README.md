# One Spreadsheet Formula That Saves an Hour

[![Competition](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tachyon0215/muse-spreadsheet1215-entry5/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tachyon0215/muse-spreadsheet1215-entry5/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun competition [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

The program writes a short entry presenting the Google Sheets formula
`=ARRAYFORMULA(IF(A2:A="","",SUMIF(A2:A,A2:A,B2:B)))`. Pasted once in C2, it
totals column B for every repeated name in column A, replacing the manual
sort, deduplicate, per-name SUMIF and lookup-back routine. The entry includes
a tiny example table, a when-to-use line, and an error checklist.

## Run

```sh
python3 main.py
```

This writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
