# Quotation Generator

A Python + Streamlit web application for creating GST-compliant quotations, replacing manual PDF editing with a simple web form.

> **Status:** Stage 1 (UI, company settings, quotation entry form), Stage 2 (GST calculation engine + PDF generation) and Stage 4 (quotation history, dashboard, validation, automated tests) are implemented. Stage 3 (bulk Excel generation, multiple-quotation ZIP export) is still a placeholder in the sidebar.

## ✨ Latest Feature: Multiple Company Support

Manage multiple company profiles and generate quotations from any of them! Each company has:
- Independent company details (address, GSTIN, PAN, etc.)
- Custom quotation prefix
- Unique logo
- Default company setting

See [QUICK_START.md](../QUICK_START.md) for a quick guide or [MULTIPLE_COMPANIES_GUIDE.md](../MULTIPLE_COMPANIES_GUIDE.md) for detailed documentation.

## Features (current)

* **Multiple Company Settings** — manage multiple company profiles in a database, set default company, company-specific logos and quotation prefixes.
* Create Quotation page — company selector dropdown, quotation info, customer/despatch details, vehicle details, dynamic item table, live GST calculation summary.
* Decimal-based GST engine — supports Intra-State (CGST + SGST) and Inter-State (IGST), configurable rounding, amount-in-words conversion.
* PDF generation with ReportLab, modelled on the reference quotation layout (company header, voucher details, despatch/invoice boxes, items table with merged vehicle number column, tax summary, amount in words, signatures, footer).
* Sequential quotation numbering per financial year (e.g. `ASE-Q-001-26-27`), editable by the user, unique per quotation prefix.
* Quotation History — every generated quotation is saved to a local SQLite database (`data/quotations.db`); search by number, filter by customer/date, view full details, re-download the PDF, and export the filtered list to Excel.
* Duplicate quotation number protection — regenerating an existing quotation number prompts for explicit confirmation before overwriting the stored record and PDF.
* Dashboard — total quotations, total quotation value, quotations generated this month, and a recent-quotations list, all computed live from the history database.
* Field-level validation — mandatory fields, positive quantity, non-negative rate, valid GST %, at least one line item, quotation number format, duplicate detection.
* Automated unit tests (`tests/`) covering calculations, amount-in-words, quotation numbering, database persistence, validation and PDF generation.

## Planned (Stage 3)

* Manual "Add Another Quotation" flow to build several quotations before generating.
* Bulk quotation generation from an uploaded Excel file (with a downloadable template), row-level validation errors, preview and correction, and a ZIP download of all generated PDFs.

## Prerequisites

* Python 3.11 or later (tested with 3.13)
* Windows, macOS or Linux

## Installation

```powershell
cd quotation_generator
python -m pip install -r requirements.txt
```

## Running the application

```powershell
streamlit run app.py
```

Then open the URL shown in the terminal (typically `http://localhost:8501`).

## Using the application

### Company Settings (New!)

Go to **Company Settings** in the sidebar to manage one or more company profiles.

**Three tabs available:**

1. **All Companies** — View all saved companies, see which is default (marked with 🌟), quickly select a different default.
2. **Add New Company** — Add a new company with name, address, GSTIN, PAN, state, custom quotation prefix, logo, etc.
3. **Manage Companies** — Edit or delete existing companies.

For first-time setup: If you have an old `company_settings.json`, it will be automatically imported as your first company. Otherwise, a default company is created using the standard values.

**To add a company:**
1. Go to **Add New Company**
2. Fill in company details (Company Name and GSTIN are required)
3. Set a Quotation Prefix (e.g., `ASE-Q`, `TS-Q`, etc.)
4. Optionally upload a logo
5. Check "Set as default company" if this is your primary company
6. Click **Add Company**

**To switch default company:**
1. Go to **All Companies**
2. Click **Select** button next to the company you want as default
3. The company will now show a 🌟 (Default) badge

### Create Quotation

1. Open **Create Quotation**.
2. **Select a company** from the dropdown at the top (all your saved companies will appear).
3. Review the auto-generated **Quotation Number** and **Financial Year** (both editable). The quotation prefix changes based on the selected company.
4. Fill in buyer's reference, payment/delivery terms, despatch and destination details.
5. Enter customer details. Uncheck "Use same address for delivery" to enter a separate despatch address.
6. Enter the vehicle number (shown as a merged column against all items, matching the reference layout).
7. Choose the tax type — **Intra-State (CGST + SGST)** or **Inter-State (IGST)**.
8. Add line items in the table (use the **+** row button to add, the row checkbox + trash icon to delete). Amount, GST and totals update immediately.
9. Click **Generate PDF** to validate the form and create the PDF in `output/`, then use **Download PDF**. The quotation is also saved to the local history database.
10. Use **Clear Form** to reset all fields for a new quotation.
11. If you re-generate a quotation number that already exists in history, you'll be asked to confirm before it overwrites the existing record and PDF.

### Dashboard

Shows total quotations generated, total quotation value, quotations generated this month, and the 5 most recent quotations — all computed from the history database. Quick-action buttons jump straight to Create Quotation or Bulk Quotation Generator.

### Quotation History

Search by quotation number, filter by customer name and/or date range, view full details (subtotal, GST breakdown, grand total) for any quotation, re-download its PDF, and export the current filtered list to Excel.

## Project structure

```
quotation_generator/
  app.py                     # Streamlit entry point / sidebar navigation / DB initialization
  config.py                  # Paths and application defaults
  requirements.txt
  modules/
    company_settings.py      # Multiple company settings management + page (database-backed)
    quotation_form.py        # Create Quotation page (with company selector)
    quotation_history.py     # Quotation History page
    database.py              # SQLite persistence (quotations, company_settings)
    calculations.py          # Decimal GST calculation engine
    pdf_generator.py         # ReportLab PDF generation
    number_to_words.py       # Indian-currency amount-in-words conversion
    validators.py            # Form validation + duplicate quotation number check
  templates/
    quotation_template.py    # Shared ReportLab styles/constants
  tests/                     # Automated unit tests (unittest)
  data/
    quotations.db            # SQLite database (quotations + company_settings tables)
    company_settings.json    # Legacy file (auto-migrated on first run, then not needed)
  output/                    # Generated PDFs
  assets/                    # Company logos
```

## Database (SQLite)

The application uses SQLite for persistent storage:
- **Company Settings** — stored in `company_settings` table with UUIDs, timestamps, and logos
- **Quotation History** — stored in `quotations` table
- **Automatic initialization** — database schema created on first run
- **Migration** — legacy JSON settings automatically imported as first company

See [DATABASE_SCHEMA.md](../DATABASE_SCHEMA.md) for detailed schema documentation.

## Calculation reference

The calculation engine (`modules/calculations.py`) is verified against the two sample quotations:

| | Sample 1 | Sample 2 |
|---|---|---|
| Items | 600, 1500, 360, 1000 | 600, 1000, 300 |
| Subtotal | 3,460.00 | 1,900.00 |
| CGST @ 9% | 311.40 | 171.00 |
| SGST @ 9% | 311.40 | 171.00 |
| Round Off | 0.20 | 0.00 |
| Grand Total | 4,083.00 | 2,242.00 |

## Running the tests

```powershell
cd quotation_generator
python -m unittest discover -s tests -t . -v
```

The suite covers item/CGST/SGST/IGST/round-off calculations (including both sample quotations above), amount-in-words conversion, sequential quotation numbering, SQLite history persistence and duplicate detection, form validation, and PDF generation.

## Documentation

- [QUICK_START.md](../QUICK_START.md) — 2-minute getting started guide
- [MULTIPLE_COMPANIES_GUIDE.md](../MULTIPLE_COMPANIES_GUIDE.md) — Comprehensive feature guide
- [IMPLEMENTATION_SUMMARY.md](../IMPLEMENTATION_SUMMARY.md) — Technical implementation details
- [DATABASE_SCHEMA.md](../DATABASE_SCHEMA.md) — Database schema and API reference

## Troubleshooting

* **`ModuleNotFoundError`** — re-run `python -m pip install -r requirements.txt` in the same Python environment used to start Streamlit.
* **No companies configured** — Go to Company Settings → Add New Company and add at least one company.
* **Quotation number prefix is wrong** — Make sure you selected the correct company from the dropdown on the Create Quotation page.
* **Rupee symbol not visible in PDF** — ReportLab's built-in Helvetica font does not support the ₹ glyph, so PDFs use `Rs.` as the currency prefix. The Streamlit UI itself displays ₹ normally (browser font).
* **Port already in use** — run `streamlit run app.py --server.port 8502` (or any free port).
* **Company settings not saving** — ensure the `data/` folder is writable; the app creates it automatically on first run.
* **"Quotation number already exists" warning** — this is expected duplicate protection; confirm the overwrite or change the quotation number.
* **Logo not displaying** — ensure the image file is in PNG/JPG/JPEG format and re-upload in Company Settings.
* **Can't delete a company** — you must have at least one company; create another one first, then delete.

