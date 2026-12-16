# Data

| File | Rows | Description |
| --- | --- | --- |
| `shein_appliances_raw.csv` | 3,986 | Original web-scraped export from the Appliances section of SHEIN's US site (8 columns) |
| `shein_appliances_clean.csv` | 3,777 | Cleaned by `scripts/clean_data.py`: duplicates removed, numbers parsed, blanks kept. Use this for analysis and Power BI |
| `shein_appliances_complete.csv` | 3,777 | Same rows with blanks filled: missing sales set to the average (330) and flagged in `Sold Recently Is Estimate` |

Rebuild the two cleaned files at any time with:

```bash
python scripts/clean_data.py
```

See [`../reports/analyst_guide.md`](../reports/analyst_guide.md) for the full data dictionary.
