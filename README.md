<div align="center">

# 🌍 DataCo Global Supply Chain Analytics

**A supply-chain analytics project combining Python, MySQL, and Power BI**

Explore sales performance, customer activity, product demand, regional distribution, and shipping efficiency through data preparation, SQL analysis, and Power BI reporting.

![Python](https://img.shields.io/badge/Python-Analytics-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-SQL%20Analysis-4479A1?logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboards-F2C811?logo=powerbi&logoColor=black)
![License](https://img.shields.io/badge/License-Apache%202.0-blue)

[Project overview](#-project-overview) · [Dashboard gallery](#-power-bi-dashboard-gallery) · [Workflow](#-analytics-workflow) · [Setup](#-getting-started) · [Files](#-repository-contents)

</div>

---

## 📌 Contents

- [Project overview](#-project-overview)
- [Dataset at a glance](#-dataset-at-a-glance)
- [Power BI dashboard gallery](#-power-bi-dashboard-gallery)
- [KPIs and business questions](#-kpis-and-business-questions)
- [Analytics workflow](#-analytics-workflow)
- [Getting started](#-getting-started)
- [Repository contents](#-repository-contents)
- [Known limitations and reproducibility notes](#-known-limitations-and-reproducibility-notes)
- [Future improvements](#-future-improvements)
- [License](#-license)

## 🎯 Project overview

The **DataCo Global Supply Chain Analytics** project studies historical supply-chain transactions to understand how sales, customers, products, geography, and delivery operations perform. The submitted project report describes a workflow built around Python data preparation and statistical analysis, MySQL business queries, and Power BI dashboards.

The analysis is intended to help answer questions such as:

- How do sales and order values change over time?
- Which customer segments and markets contribute to sales?
- Which products, categories, and departments perform best?
- How does sales activity vary across countries and regions?
- Which shipping modes are used, and how do actual shipping days compare with scheduled days?
- How frequently are orders flagged as late?

### Project snapshot

| Area | Included in this repository |
|---|---|
| Programming and analysis | Python, pandas, NumPy, Matplotlib, Seaborn |
| Database analysis | MySQL views, aggregations, grouping, and business queries |
| Business intelligence | Power BI report (`DatacCo.pbix`) |
| Data documentation | `DescriptionDataCoSupplyChain.csv` field dictionary |
| Project documentation | `Report-DataCoSCM-DA.pdf` |

> **Dataset availability:** the PDF report describes the source dataset as containing **180,519 records and 53 variables**. The raw `DataCoSupplyChainDataset.csv` file is not included in this GitHub repository; the CSV currently included is a field-description dictionary, not the transaction-level dataset.

## 📊 Dataset at a glance

The data dictionary describes fields across these business domains:

| Domain | Example fields |
|---|---|
| Orders and sales | `Order Id`, `order date (DateOrders)`, `Sales`, `Order Item Total`, `Order Status` |
| Customers | `Customer Id`, `Customer Segment`, `Customer City`, `Customer Country` |
| Products | `Product Name`, `Category Name`, `Department Name`, `Product Price` |
| Geography | `Market`, `Order Region`, `Order Country`, `Order State`, `Latitude`, `Longitude` |
| Shipping | `Shipping Mode`, `Days for shipping (real)`, `Days for shipment (scheduled)`, `Delivery Status` |
| Profit and risk | `Order Profit Per Order`, `Benefit per order`, `Order Item Profit Ratio`, `Late_delivery_risk` |

The dictionary also describes transaction types, order status, customer segments, and product availability. See [`DescriptionDataCoSupplyChain.csv`](DescriptionDataCoSupplyChain.csv) for the field descriptions supplied with the project.

## 🖥️ Power BI dashboard gallery

The uploaded PBIX file contains **four report pages**. The first image below is the executive dashboard screenshot embedded in the project PDF. The other three are **layout previews reconstructed from the PBIX page definitions**: they show the report's visual structure but do not render data values. Open the PBIX in Power BI Desktop to explore the actual report visuals and slicers.

### 1. Executive dashboard — `DashBoard`

<p align="center">
  <a href="assets/dashboards/01-executive-dashboard.png"><img src="assets/dashboards/01-executive-dashboard.png" alt="Executive DataCo supply chain dashboard screenshot" width="100%" /></a>
</p>

The executive page includes a sales-by-order-date trend, market distribution, customer-segment distribution, a country slicer, and KPI cards. The screenshot embedded in the PDF displays the following card values:

| Card label in screenshot | Displayed value |
|---|---:|
| Total Sales | 36.78M |
| Total Item | 33.05M |
| Total Customer | 180.519K |
| Total Profit Order | 3.97M |

*These are the values visible in the supplied report screenshot; they should be checked against the current PBIX filters and refreshed data before being treated as final business results.*

<details>
<summary>Executive page visuals</summary>

- Sales on Order Date — line chart
- Customer Segment — donut chart
- Market Distribution — pie chart
- Country — slicer
- KPI cards and a page navigator

</details>

### 2. Customer details — `Customer Details`

<p align="center">
  <a href="assets/dashboards/02-customer-details-layout.png"><img src="assets/dashboards/02-customer-details-layout.png" alt="Customer Details Power BI layout preview" width="100%" /></a>
</p>

This page is structured around customer and location analysis, including customer geography, sales by country, transaction type, a customer detail table, total sales on order items, and product by region. A customer-segment filter is also present.

<details>
<summary>Customer page visuals</summary>

- Customer Geography — filled map
- Sales by Country — column chart
- Type of Transaction — pie chart
- Customer and order information — detail table
- Total Sales on order items — line/column combination chart
- Product by Region — treemap
- Customer Segment — slicer

</details>

### 3. Product details — `Product Details`

<p align="center">
  <a href="assets/dashboards/03-product-details-layout.png"><img src="assets/dashboards/03-product-details-layout.png" alt="Product Details Power BI layout preview" width="100%" /></a>
</p>

This page focuses on product sales, product mix, and department performance. It includes product-by-region and product-detail tables, a product sales chart, a product-and-department visual, and a product-name slicer.

<details>
<summary>Product page visuals</summary>

- Product by Region — pivot table
- Sale of Product — clustered bar chart
- Product & Department — area chart
- Product detail — pivot table
- Product Name — slicer
- KPI cards and a page navigator

</details>

### 4. Shipping and delivery — `Shipping & Delivery`

<p align="center">
  <a href="assets/dashboards/04-shipping-delivery-layout.png"><img src="assets/dashboards/04-shipping-delivery-layout.png" alt="Shipping and Delivery Power BI layout preview" width="100%" /></a>
</p>

This page is organized around shipping mode, delivery status, shipping duration, transaction type, and profit on sales. It includes a benefit-per-order filter and a shipping-schedule comparison.

<details>
<summary>Shipping page visuals</summary>

- Shipping Schedule — line chart comparing real and scheduled shipping days
- Shipping Mode — pie chart
- Transaction Type — donut chart
- Delivery Status — KPI and gauge visuals
- Profit on Sales — bar chart
- Benefit per order — slicer

</details>

> **Why are three previews labeled as layouts?** The PDF contains one embedded dashboard screenshot, while the PBIX contains four report pages. The additional page previews were generated from the PBIX visual metadata so every page can be represented here without inventing chart values. They are not substitutes for Power BI screenshots.

**Open the interactive report:** [Download / open `DatacCo.pbix`](DatacCo.pbix) in Microsoft Power BI Desktop. GitHub README pages can display static images and links, but they cannot run a `.pbix` report or its slicers inline.

## 📈 KPIs and business questions

The project report documents the following KPI definitions for the Power BI reporting layer:

| KPI | Intended meaning |
|---|---|
| Total Sales | Overall sales revenue |
| Total Profit | Total recorded profit |
| Total Orders | Number of distinct orders |
| Total Customers | Number of unique customers |
| Total Units Sold | Total quantity of products sold |
| Average Order Value | Average revenue per order |
| Late Orders | Number of orders flagged as late |
| Late Delivery % | Percentage of late orders |
| Average Shipping Days | Average shipping duration |
| MoM Sales Growth % | Monthly percentage change in sales |

The report describes the use of date, region, market, category, shipping-mode, and customer-segment filters. Exact DAX definitions are not documented in the repository's README or SQL file, so validate the measures inside the PBIX before reusing them in another model.

## 🔄 Analytics workflow

```mermaid
flowchart LR
    A[DataCo transaction dataset] --> B[Python data preparation]
    B --> C[Exploratory and statistical analysis]
    C --> D[Cleaned data]
    D --> E[MySQL database]
    E --> F[SQL views and business queries]
    F --> G[Power BI data model]
    G --> H[Interactive report pages]
    H --> I[Business monitoring and decisions]
```

### Python — preparation and exploratory analysis

The supplied `Project2026.py` script includes work on:

- Column-name standardization and duplicate checks.
- Missing-value checks and handling of the order ZIP-code field.
- Central tendency, dispersion, skewness, and kurtosis.
- Density plots, correlation matrices, and scatter plots.
- IQR-based outlier detection and outlier summaries.
- Order and shipping date conversion to datetime values.
- Loading a cleaned CSV into MySQL through SQLAlchemy.

### MySQL — business analysis

`DataCoSQL.sql` defines views intended to separate customer, order, shipping, and product details. It also contains analytical queries for order counts, order items, units sold, sales, shipping modes, and regional performance.

### Power BI — reporting

`DatacCo.pbix` contains four report pages: `DashBoard`, `Customer Details`, `Product Details`, and `Shipping & Delivery`. The report uses charts, KPI cards, tables, maps, slicers, and page navigation to explore the supply-chain data.

## 🚀 Getting started

### Prerequisites

- Python 3.x
- MySQL Server and a MySQL client
- Microsoft Power BI Desktop (for opening and interacting with the PBIX)
- The original DataCo transaction CSV, obtained separately from the dataset source referenced by the project report

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Install Python dependencies

Run these commands in a terminal, not inside the Python script:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install pandas numpy matplotlib seaborn sqlalchemy pymysql
```

### 3. Add the source dataset

Place the original transaction-level CSV in a local data folder. The script currently refers to hard-coded Windows paths such as `C:/Users/.../DataCoSupplyChainDataset.csv`; update those paths to match your machine before running it. The cleaned CSV path used for the MySQL import must also point to the file you generated.

### 4. Configure MySQL

Create the `dataco` database, import the cleaned dataset into a table, and make the table name consistent throughout `DataCoSQL.sql`. The SQL currently references both `datacosupplychaindataset` and `dataco_supplychain` in different places.

After correcting the SQL issues noted below, execute the script using your MySQL client:

```bash
mysql -u <your-user> -p dataco < DataCoSQL.sql
```

### 5. Open the Power BI report

1. Open [`DatacCo.pbix`](DatacCo.pbix) in Power BI Desktop.
2. Update the source path/credentials if Power BI prompts for them.
3. Refresh the model after connecting the source dataset.
4. Use the report page tabs and slicers to explore the report.

## 📁 Repository contents

```text
DataCo-Global-Supply-Chain-Analytics/
├── assets/
│   └── dashboards/
│       ├── 01-executive-dashboard.png
│       ├── 02-customer-details-layout.png
│       ├── 03-product-details-layout.png
│       ├── 04-shipping-delivery-layout.png
│       └── PREVIEW-NOTES.md
├── DataCoSQL.sql
├── DatacCo.pbix
├── DescriptionDataCoSupplyChain.csv
├── LICENSE
├── Project2026.py
├── README.md
└── Report-DataCoSCM-DA.pdf
```

## ⚠️ Known limitations and reproducibility notes

This repository is a project snapshot; the following items should be addressed before treating it as a turnkey or production-ready analytics pipeline:

1. **Raw data is not included.** `DescriptionDataCoSupplyChain.csv` is a data dictionary. The transaction-level source CSV referenced by the Python script is absent.
2. **Python paths are machine-specific.** `Project2026.py` uses absolute Windows paths and reads the source file multiple times. Replace these with a configurable project-relative path.
3. **The Python script needs cleanup before execution.** It contains shell-style `pip install` statements inside the `.py` file and non-breaking-space characters in an indented section; the submitted file currently fails Python compilation. Install packages in the terminal and normalize the script's whitespace first.
4. **Database credentials should not be hard-coded.** The script includes a local MySQL username/password in its connection setup. Use environment variables or a local, untracked configuration file instead.
5. **The SQL needs validation.** The `Product_Details` view has a missing comma between `Product Category Id` and `Product Description`. Table names also differ between the initial query and the view definitions.
6. **Dashboard evidence is incomplete.** The PDF embeds an executive dashboard screenshot, but the PBIX contains three additional report pages without corresponding screenshots in the PDF. Their README images are explicitly labeled structural previews.
7. **Report chapter and PBIX page counts differ.** The PDF describes a six-area dashboard plan; the uploaded PBIX currently exposes four report tabs. This README documents the four tabs present in the PBIX.

## 🧭 Future improvements

- Add the raw dataset or provide a clear, stable download/source instruction and data license.
- Refactor the Python script into reusable functions with configurable paths and environment-based credentials.
- Correct and validate the SQL views and standardize database/table naming.
- Add a `requirements.txt`, data-quality checks, and reproducible run instructions.
- Export authentic Power BI screenshots for all report tabs and replace the structural previews.
- Document the DAX measures and the business definitions used for each KPI.

## 📄 License

This project is distributed under the [Apache License 2.0](LICENSE).

---

<div align="center">

**DataCo Global Supply Chain Analytics** · Python · MySQL · Power BI

</div>
