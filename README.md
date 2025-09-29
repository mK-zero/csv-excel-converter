# CSV -> Clean Excel Converter

A lightweight Python automation tool to clean messy CSVs and export a styled Excel file. 

## System Overview
- Load raw CSV files (messy data, inconsistent formatting)
- Apply cleaning operations (strip whitespace, fix headers, normalize dates, remove duplicates)
- Export a professional, styled Excel (.xlsx)

## Architecture
```mermaid
    flowchart TD
        A[Raw CSV File] --> B["Data Loader (pandas)"]
        B --> C[Cleaning Engine]
        C --> D[Excel Formatter]
        D --> E[Export Module]
        E --> F["Clean Excel File (.xlsx)"]

        subgraph Cleaning Engine
            C1[Header Normalizer]
            C2[Date Parser]
            C3[Duplicate Remover]
            C4[Whitespace Trimmer]
        end

```