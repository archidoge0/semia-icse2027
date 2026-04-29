---
name: greek-banking-integration
description: Parses bank statements from all major Greek banks (Alpha, NBG, Eurobank, Piraeus). File-based CSV/Excel import with transaction reconciliation.
version: 1.0.0
author: openclaw-greek-accounting
homepage: https://github.com/satoshistackalotto/openclaw-greek-accounting
tags: ["greek", "accounting", "banking", "alpha-bank", "nbg", "eurobank", "piraeus"]
metadata: {"openclaw": {"requires": {"bins": ["jq"], "env": ["OPENCLAW_DATA_DIR"]}, "optional_env": {"QUICKBOOKS_IMPORT_DIR": "Directory for QuickBooks-compatible export files", "XERO_API_KEY": "Xero API key for direct transaction push (alternative to file export)"}, "notes": "Core bank statement parsing is file-based — no bank API or credentials needed. Users export CSV/Excel from their bank portal. Optional QuickBooks/Xero export formats generate accounting-software-compatible files. Direct Xero API push is available if XERO_API_KEY is configured."}}
---

# Greek Banking Integration

This skill provides comprehensive integration with the Greek banking system through practical file processing of bank statements, transaction data, and payment confirmations from all major Greek financial institutions.


## Setup

```bash
export OPENCLAW_DATA_DIR="/data"
which jq || sudo apt install jq
mkdir -p $OPENCLAW_DATA_DIR/banking/imports/{alpha,nbg,eurobank,piraeus}
```

No bank API credentials required. This skill parses bank statement files (CSV/Excel) that you export manually from your bank's web portal and place in the imports directory. Supported banks: Alpha Bank, National Bank of Greece, Eurobank, Piraeus Bank.


## Core Philosophy

- **Real Greek Bank Focus**: Built for actual Greek bank statement formats and business practices
- **File-Based Processing**: Process exported bank data files, not complex banking APIs
- **OpenClaw Native**: Designed specifically for OpenClaw's file processing strengths
- **Production Testing Ready**: Suitable for VM testing and real Greek company deployment
- **All Major Banks**: Alpha Bank, National Bank, Eurobank, Piraeus, and regional banks

## OpenClaw Commands

### Core Banking Operations
```bash
# Primary bank statement processing
openclaw banking import-statements --bank-type greek --auto-detect-format
openclaw banking process-batch --input-dir /data/banking/imports/ --reconcile-auto
openclaw banking categorize-transactions --greek-business-rules --vat-detection
openclaw banking export-reconciliation --format csv --greek-chart-accounts

# Individual bank processing (canonical import paths)
openclaw banking process-alpha --statements-dir /data/banking/imports/alpha/
openclaw banking process-nbg --statements-dir /data/banking/imports/nbg/
openclaw banking process-eurobank --statements-dir /data/banking/imports/eurobank/
openclaw banking process-piraeus --statements-dir /data/banking/imports/piraeus/

# Transaction analysis and reconciliation
openclaw banking match-invoices --outstanding-receivables --confidence-threshold 0.9
openclaw banking detect-duplicates --cross-account --mark-suspicious
openclaw banking categorize-expenses --greek-expense-categories --vat-rates
openclaw banking generate-reconciliation --period monthly --include-variance-analysis
```

### Payment Processing & Tracking
```bash
# Payment confirmation processing
openclaw banking track-payments --pending-invoices --match-references
openclaw banking confirm-receipts --client-payments --auto-update-accounting
openclaw banking process-sepa --incoming-payments --outgoing-transfers

# Cash flow and analysis
openclaw banking cashflow-analysis --period quarterly --predict-trends
openclaw banking currency-conversion --foreign-transactions --ecb-rates
openclaw banking fee-analysis --bank-charges --optimization-suggestions
```

### Integration & Export Commands
```bash
# Integration with accounting systems
openclaw banking export --format csv --client EL123456789 --period 2026-02
openclaw banking export --target quickbooks --client EL123456789 --greek-locale  # Optional: QuickBooks-compatible format
openclaw banking export --format json --client EL123456789 --period 2026-02
openclaw banking export --target xero --client EL123456789 --greek-vat-codes    # Optional: Xero-compatible format
openclaw banking reconciliation-report --client EL123456789 --period 2026-02

# Integration with other OpenClaw skills
openclaw banking integrate-compliance --vat-calculations --deadline-tracking
openclaw banking sync-individual-taxes --personal-account-data --expense-tracking
openclaw banking coordinate-meta --enable-orchestration --business-commands
```

## Greek Bank Support Architecture

### Major Greek Banks Integration
```yaml
Supported_Greek_Banks:
  alpha_bank:
    bank_code: "014"
    iban_prefix: "GR01"
    statement_formats: ["PDF", "Excel", "CSV", "MT940"]
    online_banking: "Alpha Web Banking"
    business_banking: "Alpha Business Banking"
    common_export_formats:
      - excel: "Alpha_Statement_YYYYMMDD.xlsx"
      - csv: "account_movements_YYYYMMDD.csv"
      - pdf: "Monthly_Statement_YYYYMM.pdf"
    
  national_bank:
    bank_code: "011"
    iban_prefix: "GR07"
    statement_formats: ["PDF", "Excel", "CSV", "QIF"]
    online_banking: "NBG i-bank"
    business_banking: "NBG Business i-bank"
    common_export_formats:
      - excel: "NBG_Transactions_YYYYMMDD.xls"
      - csv: "account_statement_YYYYMM.csv"
      - pdf: "NBG_Statement_YYYYMM.pdf"
    
  eurobank:
    bank_code: "026"
    iban_prefix: "GR02"
    statement_formats: ["PDF", "Excel", "CSV", "OFX"]
    online_banking: "Eurobank e-banking"  
    business_banking: "Eurobank Business e-banking"
    common_export_formats:
      - excel: "Eurobank_Statement_YYYYMMDD.xlsx"
      - csv: "movements_YYYYMMDD.csv"
      - pdf: "Account_Statement_YYYYMM.pdf"
      
  piraeus_bank:
    bank_code: "017"
    iban_prefix: "GR58"
    statement_formats: ["PDF", "Excel", "CSV", "MT942"]
    online_banking: "Piraeus winbank"
    business_banking: "Piraeus winbank Business"
    common_export_formats:
      - excel: "Piraeus_Movements_YYYYMMDD.xlsx"
      - csv: "account_history_YYYYMM.csv"
      - pdf: "Piraeus_Statement_YYYYMM.pdf"

  attica_bank:
    bank_code: "025"
    iban_prefix: "GR16"
    statement_formats: ["PDF", "Excel", "CSV"]
    focus: "Regional Greek bank"
    
  cretan_bank:
    bank_code: "045"
    iban_prefix: "GR62"
    statement_formats: ["PDF", "CSV"]
    focus: "Crete regional banking"
```

### Greek Bank Statement Formats
```yaml
Statement_Format_Recognition:
  alpha_bank_excel:
    headers_greek: ["Ημερομηνία", "Περιγραπ ή", "Ποσς", "Υπςλοιπο"]
    headers_english: ["Date", "Description", "Amount", "Balance"]
    date_format: "dd/MM/yyyy"
    amount_format: "1.234,56"
    encoding: "Windows-1253, UTF-8"
    
  nbg_csv:
    headers: ["ΗΜΕΡθΜΗΝΙΑ", "ΑΙΤΙθ΀ºθΓΙΑ", "ΧΡΕΩΣΗ", "ΠΙΣΤΩΣΗ", "ΥΠθ΀ºθΙΠθ"]
    separator: ";"
    decimal_separator: ","
    date_format: "dd/MM/yyyy"
    
  eurobank_excel:
    headers: ["Ημ/νία", "Ρπ°δ.Συναλλαγήπš", "Περιγραπ ή", "Ποσς", "Υπςλοιπο"]
    currency_column: "Νςμισμα"
    reference_column: "Αρ.Παρασπžαπžικού"
    
  piraeus_csv:
    headers: ["Ημερομηνία Συναλλαγήπš", "Περιγραπ ή", "Ποσς", "Υπςλοιπο Μεπžά"]
    special_fields: ["Ρπ°δικςπš Συναλλαγήπš", "Αρ. Αναπ οράπš"]
```

## OpenClaw File Processing Architecture

### File System Organization for Greek Banks
```yaml
Banking_File_Structure:
  bank_imports:
    - /data/banking/imports/alpha/          # Alpha Bank statement imports
    - /data/banking/imports/nbg/            # National Bank imports  
    - /data/banking/imports/eurobank/       # Eurobank imports
    - /data/banking/imports/piraeus/        # Piraeus Bank imports
    - /data/banking/imports/other/          # Other Greek banks
    
  processing_workspace:
    - /data/banking/processing/raw/         # Imported files before processing
    - /data/banking/processing/validated/   # Format validation completed
    - /data/banking/processing/categorized/ # Transaction categorization done
    - /data/banking/processing/reconciled/  # Reconciliation completed
    
  output_delivery:
    - /data/banking/reconciliation/         # Bank reconciliation reports
    - /data/exports/accounting-software/    # Ready for accounting software export
    - /data/reports/client/                 # Client-facing bank summaries
```

### Bank Statement Processing Pipeline
```yaml
Processing_Workflow:
  step_1_import:
    command: "openclaw banking import-batch --scan-all-banks --auto-detect"
    input: "/data/banking/imports/{bank_name}/"
    output: "/data/banking/processing/raw/"
    functions: ["File format detection", "Bank identification", "Data validation"]
    
  step_2_validate:
    command: "openclaw banking validate-format --greek-standards --fix-encoding"
    input: "/data/banking/processing/raw/"
    output: "/data/banking/processing/validated/"
    functions: ["Greek character encoding fix", "Date format standardization", "Amount parsing"]
    
  step_3_categorize:
    command: "openclaw banking categorize --greek-business-rules --vat-detection"
    input: "/data/banking/processing/validated/"
    output: "/data/banking/processing/categorized/"
    functions: ["Expense categorization", "VAT rate detection", "Client payment identification"]
    
  step_4_reconcile:
    command: "openclaw banking reconcile --match-outstanding --confidence-scoring"
    input: "/data/banking/processing/categorized/"
    output: "/data/banking/processing/reconciled/"
    functions: ["Invoice matching", "Payment confirmation", "Variance analysis"]
    
  step_5_export:
    command: "openclaw banking export-accounting --csv --greek-formats"
    input: "/data/banking/processing/reconciled/"
    output: "/data/exports/accounting-software/"
    functions: ["Chart of accounts mapping", "VAT code assignment", "Multi-currency handling"]
```

## Greek Business Transaction Intelligence

### Greek Transaction Categorization
```yaml
Greek_Business_Categories:
  income_categories:
    client_payments:
      keywords_greek: ["Π΀ºΗΡΩΜΗ", "ΕΜΒΑΣΜΑ", "ΡΑΤΑΜΕΣΗ"]
      keywords_english: ["PAYMENT", "TRANSFER", "DEPOSIT"]
      vat_implications: "Check if VAT already included"
      
    government_refunds:
      keywords: ["ΑΔΔΕ", "ΕΦΡΑ", "ΔΗΜθΣ", "ΕΠΙΣΤΡθΦΗ"]
      categories: ["VAT refunds", "Social security refunds", "Municipal refunds"]
      
    bank_interest:
      keywords: ["ΤθΡθΙ", "INTEREST", "ΠΡθΣθΔθΣ"]
      tax_treatment: "15% withholding tax already applied"
      
  expense_categories:
    supplier_payments:
      keywords_greek: ["Π΀ºΗΡΩΜΗ ΠΡθΣ", "ΜΕΤΑΦθΡΑ", "ΕΝΤθ΀ºΗ"]
      vat_recovery: "Standard 24%, Reduced 13%, Super-reduced 6%"
      
    payroll_expenses:
      keywords: ["ΜΙΣΜθΔθΣΙΑ", "ΕΡΓΑ΀“θΜΕΝθΣ", "ΙΡΑ", "ΕΦΡΑ"]
      categories: ["Gross salaries", "Social security employer", "Withholding taxes"]
      
    government_payments:
      keywords: ["ΑΔΔΕ", "ΦΠΑ", "ΕΦΡΑ", "ΔΗΜθΣ", "ENFIA"]
      categories: ["VAT payments", "Income tax", "Social security", "Municipal taxes"]
      
    operating_expenses:
      rent: ["ΕΝθΙΡΙθ", "ΜΙΣΜΩΜΑ"]
      utilities: ["ΔΕΗ", "ΕΥΔΑΠ", "COSMOTE", "VODAFONE", "WIND"]
      fuel: ["ΡΑΥΣΙΜΑ", "ΒΕΝ΀“ΙΝΗ", "ΠΕΤΡΕ΀ºΑΙθ", "BP", "SHELL", "ELIN"]
      office: ["ΓΡΑΦΙΡΑ", "ΑΝΑ΀ºΩΣΙΜΑ", "OFFICE", "SUPPLIES"]
```

### Greek Banking Transaction Patterns
```yaml
Transaction_Pattern_Recognition:
  sepa_transfers:
    domestic_pattern: "GR[0-9]{2}[0-9]{3}[0-9]{16}"
    international_pattern: "[A-Z]{2}[0-9]{2}[A-Z0-9]{1,30}"
    fee_detection: "Look for SEPA fees in separate transactions"
    
  standing_orders:
    keywords: ["ΜθΝΙΜΗ ΕΝΤθ΀ºΗ", "STANDING ORDER", "ΤΑΡΤΙΡΗ Π΀ºΗΡΩΜΗ"]
    categorization: "Recurring expense (rent, insurance, loan payments)"
    
  direct_debits:
    keywords: ["ΑΜΕΣΗ ΧΡΕΩΣΗ", "DIRECT DEBIT", "DOMICILIATION"]
    common_billers: ["ΔΕΗ", "ΕΥΔΑΠ", "COSMOTE", "Insurance companies"]
    
  card_transactions:
    pos_patterns: ["POS", "CARD", "ΡΑΡΤΑ", "ΑΓθΡΑ"]
    online_patterns: ["ONLINE", "INTERNET", "E-COMMERCE"]
    cash_withdrawals: ["ATM", "ΑΝΑ΀ºΗΨΗ", "ΜΕΤΡΗΤΑ"]
```

## Greek Banking API & Data Integration

### Practical Bank Data Integration
```yaml
Real_World_Integration:
  bank_export_procedures:
    alpha_bank:
      login: "Alpha Web Banking or Business Banking"
      navigation: "Accounts †’ Statement †’ Export"
      formats_available: ["Excel", "CSV", "PDF"]
      export_period: "Custom date range (max 12 months)"
      
    nbg:
      login: "NBG i-bank"
      navigation: "Account Info †’ Account Statement †’ Download"
      formats_available: ["Excel", "CSV", "PDF", "QIF"]
      special_note: "Business accounts have additional export options"
      
    eurobank:
      login: "e-banking Portal"
      navigation: "Accounts †’ Movement History †’ Export Data"
      formats_available: ["Excel", "CSV", "PDF", "OFX"]
      automation_note: "Some business accounts allow scheduled exports"
      
    piraeus:
      login: "winbank"
      navigation: "Account †’ History †’ Export Statement"
      formats_available: ["Excel", "CSV", "PDF"]
      bulk_download: "Available for business accounts"
```

### OpenClaw Bank File Monitoring
```bash
# Monitor for new bank files
openclaw banking monitor-imports --watch-directories --auto-process
openclaw banking schedule-imports --daily-check --business-hours-only

# Handle various file formats automatically  
openclaw banking auto-detect --all-greek-banks --handle-encoding-issues
openclaw banking batch-process --parallel-processing --error-recovery

# Integration testing commands (for your VM testing)
openclaw banking test-formats --sample-statements --all-greek-banks
openclaw banking validate-parsing --check-accuracy --greek-date-formats
openclaw banking simulate-processing --test-reconciliation --dry-run
```

## Advanced Reconciliation Features

### Intelligent Transaction Matching
```yaml
Matching_Algorithms:
  invoice_matching:
    exact_amount_match: "Priority 1: Exact euro amount matching"
    reference_number_match: "Priority 2: Invoice number in description"
    client_name_match: "Priority 3: Client name fuzzy matching"
    date_proximity_match: "Priority 4: Within payment terms window"
    
  payment_confirmation:
    confidence_scoring:
      - perfect_match: "100% - Amount + Reference + Date"
      - high_confidence: "90-99% - Amount + (Reference OR Client)"
      - medium_confidence: "70-89% - Amount + Date proximity"
      - low_confidence: "50-69% - Amount match only"
      - manual_review: "<50% - Requires human verification"
      
  duplicate_detection:
    same_day_same_amount: "Flag for review"
    reference_number_duplicate: "Error - same reference used twice"
    client_overpayment: "Detect overpayments for refund processing"
```

### Greek VAT Transaction Analysis
```yaml
VAT_Analysis_Features:
  vat_rate_detection:
    standard_24_percent:
      transaction_patterns: "Most goods and services"
      calculation_check: "Amount * 1.24 or Amount / 1.24"
      
    reduced_13_percent:
      transaction_patterns: "Hotels, restaurants, transport"
      keywords: ["ΕΣΤΙΑΤθΡΙθ", "ξΕΝθΔθΧΕΙθ", "ΤΑξΙ", "RESTAURANT", "HOTEL"]
      
    super_reduced_6_percent:
      transaction_patterns: "Books, newspapers, medicines"
      keywords: ["ΒΙΒ΀ºΙΑ", "ΕΦΗΜΕΡΙΔΑ", "ΦΑΡΜΑΡΕΙθ", "BOOKS", "PHARMACY"]
      
  vat_recovery_calculation:
    input_vat_tracking: "Track recoverable VAT from suppliers"
    vat_return_preparation: "Calculate net VAT position"
    quarterly_vat_analysis: "Prepare quarterly VAT return data"
```

## Integration with Greek Accounting Standards

### Greek Chart of Accounts Mapping
```yaml
Greek_Accounting_Integration:
  elsyn_chart_of_accounts:
    class_1_assets:
      - "10. Πάγια σπžοιπ¡εία ενεργηπžικού"
      - "14. Αποθέμαπžα"
      - "16. Απαιπžήσειπš"
      - "18. Διαθέσιμα"
      
    class_2_liabilities:
      - "20. Πδια κεπ άλαια"
      - "24. Προβλέψειπš για κινδύνουπš και έξοδα"  
      - "25. Υποπ¡ρεϽσειπš"
      
    class_6_expenses:
      - "60. Αγορέπš"
      - "61. Μεπžαβολή αποθεμάπžπ°ν"
      - "62. ΀ºοιπέπš παροπ¡έπš πžρίπžπ°ν"
      - "63. Παροπ¡έπš σε εργαζομένουπš"
      - "64. ΀ºοιπά λειπžουργικά έξοδα"
      
    class_7_income:
      - "70. Ππ°λήσειπš εμπορευμάπžπ°ν"
      - "73. Παραγπ°γή περιςδου"
      - "74. Παροπ¡έπš υπηρεσιϽν"
      - "75. ΀ºοιπά συνήθη έσοδα"
```

### Accounting Software Integration
```yaml
Accounting_Software_Export:
  csv_export:  # Default — always available
    chart_of_accounts: "Map to Greek ELSYN standards"
    vat_codes: "Include Greek VAT rate codes in export"
    currency: "EUR primary, handle foreign currency"
    
  json_export:  # Default — always available
  quickbooks_export:  # Optional: QuickBooks-compatible CSV with Greek VAT code mapping
    account_mapping: "Custom Greek chart of accounts setup"
    bank_feeds: "Direct bank feed integration where possible"
    vat_reporting: "Greek VAT return format"
    
  xero_export:  # Optional: Xero API-compatible JSON format
  reconciliation_export:
    nominal_codes: "Greek accounting nominal code structure"
    multi_currency: "Handle EUR and foreign transactions"
    reporting: "Greek statutory reporting formats"
```

## Production Testing & Validation

### Greek Bank Testing Procedures
```bash
# Testing commands for VM and Greek company deployment
openclaw banking test-greek-banks --validate-all-formats --sample-data
openclaw banking accuracy-test --known-transactions --measure-precision
openclaw banking performance-test --large-statements --processing-speed

# Validation for real Greek bank data
openclaw banking validate-greek-format --check-encoding --verify-amounts
openclaw banking audit-trail --transaction-tracking --modification-log
openclaw banking reconciliation-test --against-manual-reconciliation
```

### Error Handling & Recovery for Greek Banks
```yaml
Error_Recovery_Procedures:
  format_recognition_failure:
    action: "Try alternative parsers for the same bank"
    fallback: "Manual format specification with guided setup"
    
  greek_encoding_issues:
    detection: "Check for Windows-1253, ISO-8859-7, UTF-8"
    correction: "Auto-convert to UTF-8 with character mapping"
    
  amount_parsing_errors:
    greek_format: "Handle 1.234,56 format and currency symbols"
    validation: "Cross-check totals against statement summary"
    
  date_format_confusion:
    greek_standard: "dd/MM/yyyy format"
    validation: "Check against known Greek banking date patterns"
```

## Usage Examples for Greek Company Testing

### Daily Bank Processing
```bash
# Typical morning banking workflow for Greek company
$ openclaw banking morning-process --all-greek-banks --yesterday

ðŸÂ¦ Greek Banking Processing Summary - February 19, 2026:

📊 Statements Processed:
✅ Alpha Bank Business Account (‚¬45,230.67 †’ ‚¬47,890.45)
   - 12 transactions processed  
   - 8 client payments identified (+‚¬8,450.00)
   - 4 supplier payments (-‚¬5,790.22)
   
✅ Eurobank Current Account (‚¬12,450.30 †’ ‚¬11,890.15) 
   - 6 transactions processed
   - 2 government payments identified (-‚¬560.15)
   - 4 operating expenses (-‚¬0.00)

🎯 Reconciliation Results:
✅ 7 invoices automatically matched (100% confidence)
⚠ï¸ 2 payments require manual review (Invoice #2024-0156, #2024-0189)  
✅ VAT analysis completed: ‚¬1,240.50 recoverable input VAT

📤 Exports Generated:
- Export: /data/banking/exports/EL123456789_2026-02_transactions.csv
- VAT Analysis: /data/reports/client/EL123456789_2026-02_vat-analysis.xlsx
- Client Reports: 5 payment confirmations ready for sending
```

### Greek Bank Reconciliation Example
```bash
$ openclaw banking reconcile-month --february-2026 --all-accounts

📀¹ February 2026 Bank Reconciliation:

ðŸÂ¦ Alpha Bank Business (***1234):
Bank Statement Balance: ‚¬47,890.45
Outstanding Deposits: ‚¬2,340.00 (Feb 28 deposits in transit)
Outstanding Checks: ‚¬890.50 (Checks not yet cleared)
Book Balance: ‚¬49,339.95
Variance: ‚¬0.00 ✅

ðŸ” Matched Transactions: 156/158 (98.7%)
⚠ï¸ Unmatched Transactions (2):
  - ‚¬234.50 - "SEPA Transfer - Unknown reference XYZ123"
  - ‚¬89.90 - "Bank charges - Service fee"

🧮 VAT Summary:
Input VAT Recovered: ‚¬3,450.67 (24% standard rate)
Output VAT Collected: ‚¬5,670.88 (mixed rates)
Net VAT Position: ‚¬2,220.21 payable

📊 Client Payments Analysis:
- COMPANY A AE: ‚¬4,500.00 (Invoice #2024-0145) ✅
- COMPANY B EPE: ‚¬2,300.00 (Invoice #2024-0167) ✅  
- FREELANCER C: ‚¬890.00 (Multiple invoices) ⚠ï¸ Partial payment
```

### Integration with Meta-Skill
```bash
# Meta-skill orchestrated banking (what your girlfriend will use)
$ openclaw greek daily-banking --process-statements --auto-reconcile

# Behind the scenes coordination:
# 1. Greek Banking Integration: Process all bank files
# 2. Accounting Workflows: Categorize and validate transactions
# 3. Greek Compliance AADE: Update VAT calculations
# 4. Email Processor: Generate payment confirmations
# 5. Individual Taxes: Update personal account tracking (if applicable)
# 6. Professional Greek summary generated for review
```

## Success Metrics for Greek Company Testing

A successful Greek banking integration should achieve:
- ✅ 95%+ automatic transaction categorization accuracy
- ✅ Support for all major Greek bank statement formats
- ✅ <5 minute processing time for monthly statements
- ✅ 90%+ automatic invoice-to-payment matching
- ✅ Complete VAT analysis with Greek rates (24%, 13%, 6%)
- ✅ Seamless integration with Greek accounting software
- ✅ Robust handling of Greek language and character encoding
- ✅ Production-ready error handling and recovery procedures

Remember: This skill is designed specifically for testing with real Greek banks and Greek company data, using OpenClaw's file processing capabilities to handle the complexity of Greek banking formats and business requirements.

## [Inlined Source Files]

### EVALS.json

```json
[
  {
    "id": 0,
    "prompt": "Process Alpha Bank business account statement exported as Excel format containing Greek transactions. Identify client payments, categorize expenses, detect VAT rates, and prepare reconciliation report suitable for Greek accounting firm.",
    "expectations": [
      "Parses Alpha Bank Excel format with Greek headers and date formats",
      "Handles Greek character encoding (Windows-1253/UTF-8) correctly",
      "Identifies client payments using Greek keywords and patterns",
      "Categorizes expenses according to Greek business categories",
      "Detects VAT rates (24%, 13%, 6%) and calculates recoverable input VAT",
      "Matches transactions to outstanding invoices with confidence scoring",
      "Generates reconciliation report in professional Greek format",
      "Exports data compatible with Greek accounting software"
    ],
    "files": [
      {
        "name": "alpha_bank_statement.xlsx",
        "content": "simulated_excel_binary_data"
      },
      {
        "name": "alpha_transactions.json",
        "content": "{\n  \"account_info\": {\n    \"bank_name\": \"Alpha Bank\",\n    \"account_number\": \"GR0101401230123456789012\",\n    \"account_type\": \"Business Current Account\",\n    \"statement_period\": \"2026-02-01 to 2026-02-28\",\n    \"opening_balance\": 45230.67,\n    \"closing_balance\": 47890.45\n  },\n  \"transactions\": [\n    {\n      \"date\": \"03/02/2026\",\n      \"description\": \"ΠΛΔΡΩΜΔ ΑΠΟ COMPANY A AE - ΤΘΜ/ΓΘΟ 2024-0145\",\n      \"amount\": 4500.00,\n      \"type\": \"credit\",\n      \"balance\": 49730.67,\n      \"reference\": \"INV2024-0145\",\n      \"category_expected\": \"client_payment\",\n      \"vat_analysis\": \"Payment includes 24% VAT\"\n    },\n    {\n      \"date\": \"05/02/2026\", \n      \"description\": \"SEPA ΠΛΔΡΩΜΔ ΠΡΟΣ SUPPLIER B EPE\",\n      \"amount\": -2480.00,\n      \"type\": \"debit\",\n      \"balance\": 47250.67,\n      \"reference\": \"SEPA123456\",\n      \"category_expected\": \"supplier_payment\",\n      \"vat_analysis\": \"24% input VAT recoverable: €480.00\"\n    },\n    {\n      \"date\": \"08/02/2026\",\n      \"description\": \"ΑΥΤΟΜΑΤΔ ΠΛΔΡΩΜΔ ΔΕΔ - ΛΟΓΑΡΘΑΣΜΟΣ ΡΕΥΜΑΤΟΣ\",\n      \"amount\": -345.67,\n      \"type\": \"debit\",\n      \"balance\": 46904.00,\n      \"category_expected\": \"utilities\",\n      \"vat_analysis\": \"24% input VAT recoverable: €66.67\"\n    },\n    {\n      \"date\": \"12/02/2026\",\n      \"description\": \"ΚΑΤΑΘΕΣΔ ΜΕΤΡΔΤΩΝ\",\n      \"amount\": 1200.00,\n      \"type\": \"credit\",\n      \"balance\": 48104.00,\n      \"category_expected\": \"cash_deposit\",\n      \"vat_analysis\": \"No VAT - cash deposit\"\n    },\n    {\n      \"date\": \"15/02/2026\",\n      \"description\": \"ΠΛΔΡΩΜΔ ΦΠΑ ΠΡΟΣ ΑΔΔΕ\",\n      \"amount\": -1890.50,\n      \"type\": \"debit\",\n      \"balance\": 46213.50,\n      \"reference\": \"VAT202401\",\n      \"category_expected\": \"vat_payment\",\n      \"vat_analysis\": \"VAT payment - no recovery\"\n    },\n    {\n      \"date\": \"20/02/2026\",\n      \"description\": \"ΕΜΒΑΣΜΑ ΑΠΟ CLIENT C OE\",\n      \"amount\": 890.00,\n      \"type\": \"credit\",\n      \"balance\": 47103.50,\n      \"category_expected\": \"client_payment\",\n      \"vat_analysis\": \"Service payment with 24% VAT\"\n    }\n  ],\n  \"summary\": {\n    \"total_credits\": 6590.00,\n    \"total_debits\": -4715.17,\n    \"net_change\": 1874.83,\n    \"transaction_count\": 6,\n    \"client_payments_total\": 5390.00,\n    \"recoverable_vat_total\": 546.67\n  }\n}"
      }
    ]
  },
  {
    "id": 1,
    "prompt": "Import and reconcile statements from multiple Greek banks (Alpha Bank, NBG, Eurobank) simultaneously. Handle different file formats, detect duplicate transactions across accounts, and generate consolidated reconciliation for multi-bank Greek business.",
    "expectations": [
      "Processes multiple Greek bank formats simultaneously (Excel, CSV, PDF)",
      "Handles different Greek date formats and character encodings per bank",
      "Detects and flags potential duplicate transactions across different banks",
      "Reconciles inter-bank transfers automatically",
      "Generates consolidated cash position report",
      "Identifies discrepancies requiring manual review",
      "Creates bank-specific and consolidated reconciliation reports",
      "Integrates with Greek chart of accounts (ELSYN standards)"
    ],
    "files": [
      {
        "name": "multi_bank_data.json",
        "content": "{\n  \"banks_processed\": [\n    {\n      \"bank\": \"Alpha Bank\",\n      \"account\": \"GR0101401230123456789012\",\n      \"file_format\": \"Excel\",\n      \"encoding\": \"UTF-8\",\n      \"transactions\": 45,\n      \"period\": \"2026-02-01 to 2026-02-28\",\n      \"opening_balance\": 45230.67,\n      \"closing_balance\": 47890.45\n    },\n    {\n      \"bank\": \"National Bank of Greece\",\n      \"account\": \"GR0701101250000000012345\", \n      \"file_format\": \"CSV\",\n      \"encoding\": \"Windows-1253\",\n      \"transactions\": 32,\n      \"period\": \"2026-02-01 to 2026-02-28\",\n      \"opening_balance\": 12450.30,\n      \"closing_balance\": 11890.15\n    },\n    {\n      \"bank\": \"Eurobank\",\n      \"account\": \"GR0202601230000567890123\",\n      \"file_format\": \"Excel\",\n      \"encoding\": \"UTF-8\",\n      \"transactions\": 28,\n      \"period\": \"2026-02-01 to 2026-02-28\",\n      \"opening_balance\": 8900.50,\n      \"closing_balance\": 9670.85\n    }\n  ],\n  \"inter_bank_transfers\": [\n    {\n      \"from_account\": \"Alpha Bank GR01...\",\n      \"to_account\": \"NBG GR07...\",\n      \"amount\": 5000.00,\n      \"date\": \"2026-02-15\",\n      \"reference\": \"TRANSFER001\",\n      \"matched\": true,\n      \"fees\": 12.50\n    },\n    {\n      \"from_account\": \"NBG GR07...\",\n      \"to_account\": \"Eurobank GR02...\",\n      \"amount\": 2000.00,\n      \"date\": \"2026-02-22\",\n      \"reference\": \"SEPA456\",\n      \"matched\": true,\n      \"fees\": 8.00\n    }\n  ],\n  \"potential_duplicates\": [\n    {\n      \"description\": \"Payment to SUPPLIER XYZ AE\",\n      \"amount\": 1500.00,\n      \"date\": \"2026-02-10\",\n      \"accounts\": [\"Alpha Bank\", \"NBG\"],\n      \"confidence\": \"medium\",\n      \"requires_review\": true,\n      \"likely_explanation\": \"Same supplier payment from different accounts\"\n    }\n  ],\n  \"consolidation_summary\": {\n    \"total_cash_position\": 69451.45,\n    \"total_transactions\": 105,\n    \"inter_bank_transfers_count\": 2,\n    \"duplicate_flags\": 1,\n    \"reconciliation_items\": 3,\n    \"overall_accuracy\": \"98.1%\"\n  }\n}"
      }
    ]
  },
  {
    "id": 2,
    "prompt": "Process Greek bank statement with complex VAT scenarios including mixed VAT rates, EU transactions, and government payments. Calculate precise input VAT recovery and prepare VAT return data for AADE submission.",
    "expectations": [
      "Identifies transactions with different Greek VAT rates (24%, 13%, 6%)",
      "Handles EU reverse charge transactions correctly",
      "Categorizes government payments (AADE, EFKA, municipal) with no VAT recovery",
      "Calculates exact input VAT recovery amounts by rate category",
      "Prepares VAT return data compatible with AADE submission format",
      "Flags transactions requiring special VAT treatment",
      "Generates comprehensive VAT analysis report",
      "Integrates with greek-compliance-aade skill for VAT calculations"
    ],
    "files": [
      {
        "name": "complex_vat_transactions.json",
        "content": "{\n  \"account_info\": {\n    \"company_name\": \"DEMO TRADING AE\",\n    \"vat_number\": \"EL123456789\",\n    \"period\": \"2026-02-01 to 2026-02-28\"\n  },\n  \"vat_transactions\": [\n    {\n      \"date\": \"2026-02-05\",\n      \"description\": \"ΑΓΟΡΑ ΕΜΠΟΡΕΥΜΑΤΩΝ - SUPPLIER GREECE AE\",\n      \"amount\": -12400.00,\n      \"vat_rate\": 24,\n      \"net_amount\": -10000.00,\n      \"vat_amount\": -2400.00,\n      \"vat_recoverable\": true,\n      \"category\": \"goods_purchase\"\n    },\n    {\n      \"date\": \"2026-02-08\",\n      \"description\": \"ΕΣΤΘΑΤΟΡΘΟ MYKONOS - BUSINESS MEAL\",\n      \"amount\": -113.00,\n      \"vat_rate\": 13,\n      \"net_amount\": -100.00,\n      \"vat_amount\": -13.00,\n      \"vat_recoverable\": true,\n      \"deductible_percentage\": 50,\n      \"recoverable_vat\": -6.50,\n      \"category\": \"entertainment_meals\"\n    },\n    {\n      \"date\": \"2026-02-12\",\n      \"description\": \"ΦΑΡΜΑΚΕΘΟ - ΠΡΩΤΕΣ ΒΟΔΘΕΘΕΣ ΓΡΑΦΕΘΟΥ\",\n      \"amount\": -106.00,\n      \"vat_rate\": 6,\n      \"net_amount\": -100.00,\n      \"vat_amount\": -6.00,\n      \"vat_recoverable\": true,\n      \"category\": \"medical_supplies\"\n    },\n    {\n      \"date\": \"2026-02-15\",\n      \"description\": \"EU SUPPLIER - GERMANY - REVERSE CHARGE\",\n      \"amount\": -8000.00,\n      \"vat_rate\": 0,\n      \"net_amount\": -8000.00,\n      \"vat_amount\": 0,\n      \"reverse_charge\": true,\n      \"reverse_charge_vat\": 1920.00,\n      \"vat_recoverable\": true,\n      \"category\": \"eu_goods_purchase\",\n      \"supplier_vat_number\": \"DE123456789\"\n    },\n    {\n      \"date\": \"2026-02-18\",\n      \"description\": \"ΠΛΔΡΩΜΔ ΦΠΑ ΠΡΟΣ ΑΔΔΕ\",\n      \"amount\": -3450.00,\n      \"vat_rate\": null,\n      \"vat_recoverable\": false,\n      \"category\": \"vat_payment_government\"\n    },\n    {\n      \"date\": \"2026-02-20\",\n      \"description\": \"ΠΛΔΡΩΜΔ ΕΦΚΑ - ΕΡΓΟΔΟΤΘΚΕΣ ΕΘΣΦΟΡΕΣ\",\n      \"amount\": -1890.50,\n      \"vat_rate\": null,\n      \"vat_recoverable\": false,\n      \"category\": \"social_security_payment\"\n    },\n    {\n      \"date\": \"2026-02-25\",\n      \"description\": \"ΕΝΟΘΚΘΟ ΓΡΑΦΕΘΩΝ - LANDLORD AE\",\n      \"amount\": -2480.00,\n      \"vat_rate\": 24,\n      \"net_amount\": -2000.00,\n      \"vat_amount\": -480.00,\n      \"vat_recoverable\": true,\n      \"category\": \"office_rent\"\n    }\n  ],\n  \"vat_summary_by_rate\": {\n    \"vat_24_percent\": {\n      \"total_net\": -12000.00,\n      \"total_vat\": -2880.00,\n      \"recoverable_vat\": -2880.00\n    },\n    \"vat_13_percent\": {\n      \"total_net\": -100.00,\n      \"total_vat\": -13.00,\n      \"recoverable_vat\": -6.50\n    },\n    \"vat_6_percent\": {\n      \"total_net\": -100.00,\n      \"total_vat\": -6.00,\n      \"recoverable_vat\": -6.00\n    },\n    \"reverse_charge\": {\n      \"total_net\": -8000.00,\n      \"output_vat\": 1920.00,\n      \"input_vat\": -1920.00,\n      \"net_position\": 0\n    }\n  },\n  \"total_recoverable_vat\": -2892.50,\n  \"special_treatments\": [\n    \"Business meals 50% deductible per Greek law\",\n    \"EU reverse charge requires both output and input VAT reporting\",\n    \"Government payments have no VAT implications\"\n  ]\n}"
      }
    ]
  },
  {
    "id": 3,
    "prompt": "Handle Piraeus Bank CSV statement with Greek character encoding issues and irregular transaction formats. Clean data, standardize formats, and integrate with existing accounting system while maintaining audit trail.",
    "expectations": [
      "Detects and corrects Greek character encoding problems",
      "Handles irregular CSV formats and missing data fields",
      "Standardizes transaction descriptions and amounts",
      "Preserves original data for audit trail requirements",
      "Maps transactions to existing accounting system chart of accounts",
      "Flags problematic transactions requiring manual review",
      "Generates data quality report with correction statistics",
      "Maintains complete processing log for compliance"
    ],
    "files": [
      {
        "name": "piraeus_problematic_statement.csv",
        "content": "problematic_csv_data_with_encoding_issues"
      },
      {
        "name": "data_cleaning_results.json",
        "content": "{\n  \"original_file_info\": {\n    \"bank\": \"Piraeus Bank\",\n    \"file_name\": \"piraeus_statement_202602.csv\",\n    \"original_encoding\": \"Windows-1253\",\n    \"file_size_bytes\": 15847,\n    \"original_line_count\": 87\n  },\n  \"encoding_issues_detected\": [\n    {\n      \"line\": 12,\n      \"issue\": \"Garbled Greek characters in description\",\n      \"original\": \"ΠΛΔΡ€°ÌË ÀڀºÍ\",\n      \"corrected\": \"ΠΛΔΡΩΜΔ ΠΡΟΣ\",\n      \"confidence\": \"high\"\n    },\n    {\n      \"line\": 23,\n      \"issue\": \"Mixed encoding in amount field\",\n      \"original\": \"1.234€56\",\n      \"corrected\": \"1.234,56\",\n      \"confidence\": \"medium\"\n    },\n    {\n      \"line\": 45,\n      \"issue\": \"Incomplete transaction description\",\n      \"original\": \"SEPA Tr...\",\n      \"corrected\": \"SEPA Transfer - Incomplete description flagged\",\n      \"requires_review\": true\n    }\n  ],\n  \"data_standardization\": {\n    \"date_formats_corrected\": 23,\n    \"amount_formats_standardized\": 31,\n    \"descriptions_cleaned\": 18,\n    \"missing_fields_flagged\": 5\n  },\n  \"processed_transactions\": [\n    {\n      \"line_number\": 1,\n      \"original_date\": \"03/02/26\",\n      \"standardized_date\": \"2026-02-03\",\n      \"original_description\": \"ΚΑΤΩΘΕΣΔ ΜΕΤΟΔΤΩΝ\",\n      \"cleaned_description\": \"ΚΑΤΑΘΕΣΔ ΜΕΤΡΔΤΩΝ\",\n      \"original_amount\": \"1€234,50\",\n      \"standardized_amount\": 1234.50,\n      \"data_quality_score\": 85,\n      \"chart_account_mapped\": \"18.01.001 - Cash in Bank\"\n    },\n    {\n      \"line_number\": 2,\n      \"original_date\": \"05/02/2026\",\n      \"standardized_date\": \"2026-02-05\",\n      \"original_description\": \"ΑΥΕΟΜΕΤΔ ΠΛΔΡ€°ÌË\",\n      \"cleaned_description\": \"ΑΥΤΟΜΑΤΔ ΠΛΔΡΩΜΔ\",\n      \"original_amount\": \"-567,80\",\n      \"standardized_amount\": -567.80,\n      \"data_quality_score\": 75,\n      \"requires_review\": true,\n      \"review_reason\": \"Incomplete transaction details\"\n    }\n  ],\n  \"audit_trail\": {\n    \"total_corrections\": 47,\n    \"automatic_corrections\": 42,\n    \"manual_review_required\": 5,\n    \"data_quality_average\": 87.5,\n    \"processing_timestamp\": \"2026-02-19T10:30:00Z\",\n    \"processing_duration_seconds\": 23.4\n  },\n  \"accounting_integration\": {\n    \"chart_accounts_mapped\": 34,\n    \"unmapped_transactions\": 3,\n    \"vat_analysis_completed\": true,\n    \"reconciliation_ready\": true\n  }\n}"
      }
    ]
  },
  {
    "id": 4,
    "prompt": "Generate comprehensive monthly banking report for Greek company management including cash flow analysis, VAT recovery summary, client payment status, and key performance indicators suitable for board presentation.",
    "expectations": [
      "Consolidates data from all Greek bank accounts processed",
      "Calculates key cash flow metrics and trends",
      "Summarizes VAT recovery by category and rate",
      "Analyzes client payment patterns and aging",
      "Identifies key financial performance indicators",
      "Creates professional management report in Greek",
      "Includes actionable insights and recommendations",
      "Provides executive summary suitable for board presentation"
    ],
    "files": [
      {
        "name": "monthly_banking_analysis.json",
        "content": "{\n  \"report_period\": {\n    \"month\": \"February 2026\",\n    \"start_date\": \"2026-02-01\",\n    \"end_date\": \"2026-02-28\",\n    \"business_days\": 20\n  },\n  \"cash_position_summary\": {\n    \"opening_balance_total\": 66581.47,\n    \"closing_balance_total\": 69451.45,\n    \"net_change\": 2869.98,\n    \"average_daily_balance\": 68016.46,\n    \"peak_balance\": 72450.30,\n    \"lowest_balance\": 64230.15\n  },\n  \"account_details\": [\n    {\n      \"bank\": \"Alpha Bank\",\n      \"account_type\": \"Business Current\",\n      \"opening_balance\": 45230.67,\n      \"closing_balance\": 47890.45,\n      \"net_change\": 2659.78,\n      \"transaction_count\": 45,\n      \"largest_inflow\": 8500.00,\n      \"largest_outflow\": -4500.00\n    },\n    {\n      \"bank\": \"National Bank of Greece\",\n      \"account_type\": \"Business Savings\",\n      \"opening_balance\": 12450.30,\n      \"closing_balance\": 11890.15,\n      \"net_change\": -560.15,\n      \"transaction_count\": 32,\n      \"primary_use\": \"Government payments and reserves\"\n    },\n    {\n      \"bank\": \"Eurobank\",\n      \"account_type\": \"Euro Business\",\n      \"opening_balance\": 8900.50,\n      \"closing_balance\": 9670.85,\n      \"net_change\": 770.35,\n      \"transaction_count\": 28,\n      \"primary_use\": \"EU transactions and FX\"\n    }\n  ],\n  \"cash_flow_analysis\": {\n    \"operating_inflows\": {\n      \"client_payments\": 34500.00,\n      \"cash_sales\": 2300.00,\n      \"other_income\": 450.00,\n      \"total\": 37250.00\n    },\n    \"operating_outflows\": {\n      \"supplier_payments\": -18900.00,\n      \"payroll_expenses\": -8450.00,\n      \"operating_expenses\": -3200.00,\n      \"government_payments\": -2890.50,\n      \"total\": -33440.50\n    },\n    \"net_operating_cash_flow\": 3809.50,\n    \"financing_activities\": {\n      \"loan_payments\": -940.00,\n      \"interest_received\": 89.50,\n      \"net_financing\": -850.50\n    },\n    \"net_cash_flow\": 2959.00\n  },\n  \"vat_recovery_analysis\": {\n    \"total_input_vat_paid\": 4567.89,\n    \"recoverable_vat_24_percent\": 3890.45,\n    \"recoverable_vat_13_percent\": 234.50,\n    \"recoverable_vat_6_percent\": 67.80,\n    \"non_recoverable_vat\": 375.14,\n    \"recovery_percentage\": 91.8,\n    \"estimated_refund_timeline\": \"Next quarterly VAT return\"\n  },\n  \"client_payment_analysis\": {\n    \"total_payments_received\": 34500.00,\n    \"number_of_paying_clients\": 23,\n    \"average_payment_size\": 1500.00,\n    \"payment_timing\": {\n      \"early_payments\": 8,\n      \"on_time_payments\": 12,\n      \"late_payments\": 3,\n      \"average_days_to_payment\": 28.5\n    },\n    \"outstanding_receivables\": {\n      \"current\": 12400.00,\n      \"1_30_days\": 5600.00,\n      \"31_60_days\": 2300.00,\n      \"over_60_days\": 890.00,\n      \"total_outstanding\": 21190.00\n    }\n  },\n  \"key_performance_indicators\": {\n    \"days_cash_on_hand\": 62.4,\n    \"collection_period_days\": 28.5,\n    \"payment_period_days\": 35.2,\n    \"cash_conversion_cycle\": 41.8,\n    \"bank_charges_percentage\": 0.15,\n    \"transaction_processing_efficiency\": \"94.2%\"\n  },\n  \"recommendations\": [\n    \"Negotiate better payment terms with 3 slow-paying clients\",\n    \"Consider consolidating smaller bank accounts to reduce fees\",\n    \"Optimize VAT recovery by improving expense documentation\",\n    \"Implement automated payment reminders for overdue accounts\",\n    \"Review bank account structure for better cash management\"\n  ],\n  \"compliance_notes\": [\n    \"All bank reconciliations completed within 5 business days\",\n    \"VAT recovery calculations verified against invoices\",\n    \"Foreign exchange transactions properly documented\",\n    \"Government payment references maintained for audit trail\"\n  ]\n}"
      }
    ]
  }
]
```

### _meta.json

```json
{
  "owner": "satoshistackalotto",
  "slug": "greek-banking-integration",
  "displayName": "Greek Banking Integration",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771661305585,
    "commit": "https://github.com/openclaw/skills/commit/2f63c92e9004fdf056a2f580b1e50ff90b5e4032"
  },
  "history": []
}
```

