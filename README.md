# 📊 SEC Financial Data Extraction Tool

A lightweight, policy-compliant Python pipeline to extract public financial filings (10-K, 10-Q, 8-K) directly from the **SEC EDGAR system**.

Unlike brittle web scrapers that break with UI changes, this tool utilizes the official **SEC RESTful API**, ensuring long-term stability and strict adherence to fair access rate limits.

---

## 🚀 Key Features

* **API-Based Extraction:** Fetches data via JSON endpoints, avoiding slow and unstable HTML parsing (Selenium/BS4).
* **Compliance Ready:** Automatically handles `User-Agent` identification and respects SEC rate limiting (10 requests/sec).
* **Automated Parsing:** Converts nested JSON responses into clean, analysis-ready **CSV datasets**.
* **Smart Filtering:** Automatically filters for key documents (Annual Reports, Quarterly Reports, Current Events).

## 🛠️ Requirements

* Python 3.8+
* `pandas`
* `requests`

## ⚙️ Installation

1.  Clone the repository:
    ```bash
    git clone [https://github.com/your-username/sec-data-extractor.git](https://github.com/your-username/sec-data-extractor.git)
    cd sec-data-extractor
    ```

2.  Install dependencies:
    ```bash
    pip install pandas requests
    ```

## 💻 Usage

1.  Open the script (e.g., `sec_extractor.py`).
2.  **IMPORTANT:** Update the `my_email` variable with your valid contact email (required by SEC compliance rules to identify the User-Agent).
3.  Run the script:

    ```bash
    python sec_extractor.py
    ```

4.  Check the output folder for the generated CSV file (e.g., `apple_sec_filings.csv`).

## 📄 Example Output

The tool generates a structured CSV with the following columns:

| Company | CIK | Filing Date | Form | Primary Document | Size |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Apple Inc. | 0000320193 | 2024-10-31 | 10-K | aapl-20240928.htm | 9392337 |
| Apple Inc. | 0000320193 | 2024-08-02 | 10-Q | aapl-20240629.htm | 3125000 |

## ⚠️ Disclaimer

This tool is for educational and data analysis purposes only. It retrieves public data from the U.S. Securities and Exchange Commission. Not intended for high-frequency trading or commercial redistribution without verifying SEC terms of service.

---
*Built with Python 🐍*
