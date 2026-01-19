#  Books to Scrape - Price Watcher & Data Analyzer

A Python-based web scraping and data analysis tool that extracts information for 1000 books from "Books to Scrape". This project focuses on automated data collection, cleaning categorical data into numerical formats, and providing statistical summaries.

##  Key Features

* **Full Pagination Handling:** Automatically iterates through all 50 pages of the website to collect a comprehensive dataset of 1000 books.
* **Advanced Data Cleaning:** * Converts price strings (e.g., "£51.77") into **float** values for mathematical calculation.
    * Maps categorical star ratings (e.g., "Three") to **integer** values (1-5) for quantitative analysis.
* **Opportunity Filtering:** Identifies "Best Value" books based on a dual-criteria filter (5-star rating AND price ≤ £20).
* **Statistical Reporting:** Calculates and displays the average price, price range (min/max), and total opportunity count in the terminal.

##  Tech Stack

* **Python 3.x**
* **BeautifulSoup4:** For HTML parsing and data extraction.
* **Requests:** For handling HTTP requests.
* **JSON:** For structured data storage.

##  Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/price-watcher.git](https://github.com/yourusername/price-watcher.git)
    cd price-watcher
    ```

2.  **Create and activate a virtual environment (venv):**
    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

##  Usage

Run the main script to start the scraping and analysis process:
```bash
python main.py