# Automated Sales Reporting Tool

A commercial-grade Python automation tool designed to streamline the process of consolidating, analyzing, and reporting sales data. This project demonstrates modular architecture, configuration management, logging, and automated Excel reporting with styling.

## 🚀 Features

-   **Automated Data Ingestion**: Scans input directories for raw Excel/CSV sales files.
-   **Data Validation**: Ensures all required columns exist before processing to prevent data corruption.
-   **Consolidation**: Merges data from multiple regions/sources into a single dataset.
-   **Intelligent Analysis**: Automatically generates pivot summaries by Product and Region.
-   **Professional Reporting**: Produces a styled Excel report with auto-adjusted column widths and branded headers.
-   **Robust Logging**: Tracks all operations and errors in rotating log files.
-   **Configurable**: All paths, column names, and styling options are managed via `config/settings.yaml`.

## 🛠️ Tech Stack

-   **Python 3.x**
-   **Pandas**: For high-performance data manipulation.
-   **OpenPyXL**: For advanced Excel formatting and styling.
-   **PyYAML**: For configuration management.

## 📂 Project Structure

```
automation/
├── config/
│   └── settings.yaml       # Configuration file
├── data/
│   ├── input/              # Place raw sales files here
│   └── output/             # Generated reports appear here
├── logs/                   # Execution logs
├── src/
│   ├── processor.py        # Core processing logic
│   └── ...
├── main.py                 # Entry point
├── generate_mock_data.py   # Test data generator
└── requirements.txt        # Dependencies
```

## ⚡ Quick Start

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Generate Test Data** (Optional):
    Run this script to create dummy sales files in `data/input/`:
    ```bash
    python generate_mock_data.py
    ```

3.  **Run the Automation**:
    ```bash
    python main.py
    ```

4.  **Check Results**:
    -   Find the consolidated report in `data/output/`.
    -   Check execution details in `logs/`.

## ⚙️ Configuration

Modify `config/settings.yaml` to adapt the tool to your specific data structure:

```yaml
processing:
  required_columns:
    - "Order ID"
    - "Product"
    - "Amount"
    # Add your own columns here
```

## 💼 Business Case

This tool is ideal for:
-   **Finance Teams**: Automating monthly revenue reconciliation.
-   **Sales Managers**: Consolidating regional performance reports.
-   **Operations**: Tracking inventory movement across warehouses.

---
*Created for Upwork Portfolio Demonstration*
