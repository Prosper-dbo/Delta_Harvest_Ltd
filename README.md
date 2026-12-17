# Delta Harvest Ltd. | Warehouse Data Cleaning & ETL Pipeline

A Python data-processing project that automates the ingestion, cleaning, transformation, and consolidation of warehouse CSV files into a master dataset.

## Project Overview

Warehouse data often arrives in separate CSV files and may contain inconsistent text formats, missing values, and date representations. Processing these files manually can be repetitive and make it difficult to maintain a consistent dataset.

This project uses Python and Pandas to create a repeatable ETL workflow. It discovers new CSV files, cleans and standardizes selected fields, saves cleaned outputs, updates a consolidated master dataset, and records pipeline activity in log files.

## Objectives

- Identify new CSV files in a designated raw-data folder.
- Track filenames that have previously been processed.
- Standardize column names.
- Remove rows containing missing values.
- Normalize warehouse region, product name, and category text.
- Convert SKU codes to uppercase and apply a consistent abbreviated format.
- Parse dates into a standardized datetime representation.
- Save cleaned records to a dated CSV file.
- Consolidate records into a master dataset and remove exact duplicate rows.
- Maintain timestamped logs of processing activity.

## Technology Stack

- **Python** for workflow logic.
- **Pandas** for reading, transforming, cleaning, and combining tabular data.
- **Pathlib** for filesystem paths and directory management.
- **Datetime** for timestamps and dated output filenames.

## Workflow

1. **Directory setup:** Creates folders for raw input, cleaned output, combined data, and logs.
2. **Processing history:** Reads `processed_files.txt` to identify filenames already recorded as processed.
3. **File discovery:** Finds CSV files in `data/raw/` and selects those not listed in the processing history.
4. **Extraction:** Loads each new CSV file into a Pandas DataFrame.
5. **Column standardization:** Converts column names to lowercase, trims surrounding whitespace, and replaces spaces with underscores.
6. **Data cleaning:** Drops rows with missing values and standardizes selected text fields.
7. **SKU transformation:** Converts SKU codes to uppercase and keeps the first three and last three characters, separated by an underscore.
8. **Date transformation:** Parses the `date` field using day-first interpretation and mixed-format parsing, coercing invalid values to `NaT`.
9. **Cleaned output:** Combines successfully cleaned files and saves the batch to a dated CSV in `data/cleaned/`.
10. **Master dataset:** Adds the new batch to the existing master dataset, removes exact duplicate rows, and saves `data/combined/master_data.csv`.
11. **Logging and tracking:** Writes timestamped activity to `data/logs/` and appends filenames to `processed_files.txt`.

## Expected Input Columns

After column-name standardization, the script expects the following columns:

| Column | Purpose |
|---|---|
| `warehouse_region` | Warehouse region or location |
| `sku_code` | Product stock keeping unit |
| `product_name` | Product name or description |
| `category` | Product category |
| `date` | Date associated with the record |

The script may retain additional columns, but these five fields are referenced directly by the transformation logic.

## Repository Structure

```text
Delta_Harvest_Python_Project/
├── README.md
├── DESCRIPTION.txt
├── requirements.txt
├── .gitignore
├── scripts/
│   └── Delta_Harvest_Ltd.py
└── data/
    ├── raw/
    ├── cleaned/
    ├── combined/
    └── logs/
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/delta-harvest-python-project.git
cd delta-harvest-python-project
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Add Input Files

Place your warehouse CSV files in:

```text
data/raw/
```

Ensure the CSV files include the required columns listed above.

### 4. Run the Script

Run the script from the repository root:

```bash
python scripts/Delta_Harvest_Ltd.py
```

Running from the repository root is important because the script uses `Path.cwd()` as its base directory.

## Generated Outputs

| Output | Location | Description |
|---|---|---|
| Cleaned batch | `data/cleaned/Cleaned_Data_YYYY-MM-DD.csv` | Combined cleaned records from the current run |
| Master dataset | `data/combined/master_data.csv` | Consolidated records across runs |
| Log file | `data/logs/pipeline_YYYY-MM-DD.log` | Timestamped execution messages |
| Processing history | `processed_files.txt` | Filenames recorded as processed |

## Important Implementation Notes and Limitations

The current script is a working project foundation, but it should not be described as production-ready without further testing and improvements.

- **Missing values:** `dropna()` removes a row if any field is missing. This may discard useful records and should be aligned with business rules.
- **SKU format:** The script retains only the first three and last three characters of each SKU, separated by an underscore. Confirm that this transformation preserves the identifiers required by the business.
- **Date parsing:** Invalid dates are coerced to `NaT`. The script does not currently report or quarantine those invalid records.
- **Empty batches:** If no files are successfully cleaned, the concatenation step can fail. Add an explicit empty-list check before combining.
- **File tracking:** The script appends all discovered new filenames to the processed-file history, even if an individual file failed during cleaning. Only successfully processed files should be marked complete.
- **Existing master dataset:** When the master file does not exist, the current logic initializes it with the new batch and then concatenates the same batch again. Exact duplicate removal may hide this duplication, but the initialization logic should be simplified.
- **Hard-coded inspection:** `cleaned_data[3]` assumes at least four files were cleaned successfully. It can raise an `IndexError` and should be removed or replaced with a conditional inspection.
- **Output naming:** The daily output filename uses the date only. Multiple runs on the same day overwrite the previous cleaned batch file.

These limitations are useful improvement opportunities and should be addressed before relying on the pipeline for operational reporting.

## Future Improvements

- Add required-column and data-type validation.
- Track successful and failed files separately.
- Prevent overwriting earlier same-day output files.
- Add configurable missing-value handling.
- Validate SKU transformations against formal business rules.
- Generate a data-quality summary for each run.
- Add unit tests and exception handling for individual transformation steps.
- Add command-line options for input and output directories.

## Author

**Rosper**

Add your professional name, GitHub profile, and LinkedIn profile before publishing.

## Disclaimer

This project is intended for learning and portfolio demonstration. Confirm that you have permission to publish any company data or business-specific information before making the repository public.
