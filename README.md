# 🛍️ Retail Sales & Customer Insights Dashboard

An end-to-end **Data Analytics project** that demonstrates the complete analytics workflow using **Python**, **MySQL**, and **Power BI**. The project focuses on cleaning retail sales data, performing SQL-based business analysis, and creating an interactive dashboard to uncover customer and sales insights.

---

## 📸 Dashboard Preview

![Dashboard Preview](dashboard_preview.png)

---

# 📖 Overview

This project analyzes retail sales and customer shopping behavior to help identify sales trends, customer preferences, and business opportunities.

The project covers the complete data analytics process:

- Data Loading using Python
- Exploratory Data Analysis (EDA)
- Data Cleaning & Feature Engineering
- Data Storage in MySQL
- Business Analysis using SQL
- Interactive Dashboard Development in Power BI

---

# 📂 Dataset

The dataset contains retail customer shopping information, including:

- Customer ID
- Age
- Gender
- Item Purchased
- Category
- Purchase Amount
- Location
- Size
- Color
- Season
- Review Rating
- Subscription Status
- Shipping Type
- Discount Applied
- Promo Code Used
- Payment Method
- Frequency of Purchases

---

# 🛠️ Tools & Technologies

- Python
- Pandas
- SQLAlchemy
- MySQL
- Power BI
- Git & GitHub

---

# 🚀 Project Workflow

## 1. Data Loading

- Imported the retail sales dataset using Pandas.
- Loaded the data into a DataFrame for analysis.

---

## 2. Exploratory Data Analysis (EDA)

Performed initial data exploration by:

- Understanding dataset structure
- Checking missing values
- Viewing summary statistics
- Exploring data distributions

---

## 3. Data Cleaning & Feature Engineering

The dataset was cleaned and transformed by:

- Filling missing review ratings using category-wise median values
- Renaming columns using snake_case
- Creating a new **Age Group** column
- Converting purchase frequency into numeric days
- Removing unnecessary columns
- Exporting the cleaned dataset to MySQL

---

## 4. SQL Business Analysis

Performed SQL queries to answer business questions such as:

- Total Revenue
- Revenue by Product Category
- Top Selling Products
- Average Purchase Amount
- Customer Purchase Trends
- Sales by Season
- Customer Demographics
- Subscription Analysis

---

## 5. Power BI Dashboard

Designed an interactive dashboard featuring:

### KPI Cards

- Total Revenue
- Number of Customers
- Average Purchase Amount
- Average Review Rating

### Visualizations

- Revenue by Category
- Top 5 Products
- Sales by Age Group
- Sales by Season
- Subscription Status

### Interactive Filters

- Gender
- Category
- Shipping Type

---

# 📊 Key Insights

- Clothing generated the highest revenue among all product categories.
- Young Adult customers contributed the highest sales.
- Customer spending remained relatively consistent across seasons.
- Around **27%** of customers have an active subscription.
- The average customer review rating is **3.75**, indicating positive customer satisfaction.

---

# 📁 Project Structure

```text
Retail-Sales-Customer-Insights-Dashboard/
│
├── README.md
├── LICENSE
├── customer_shopping_behavior.csv
├── data_preprocessing.py
├── retail_sales_analysis.sql
├── Retail_Sales_Customer_Insights.pbix
└── dashboard_preview.png
```

---

# ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/retail-sales-customer-insights-dashboard.git
```

### 2. Install dependencies

```bash
pip install pandas sqlalchemy pymysql
```

### 3. Create a MySQL database

Create a database in MySQL and update your database credentials inside the Python script.

---

### 4. Run the preprocessing script

```bash
python data_preprocessing.py
```

This script will:

- Load the dataset
- Clean and transform the data
- Create new features
- Store the processed data into MySQL

---

### 5. Execute SQL Queries

Open the SQL file in MySQL Workbench and run the queries to generate business insights.

---

### 6. Open Power BI Dashboard

Open the `.pbix` file in Power BI Desktop and refresh the data if required.

---

# 📌 Results

This project demonstrates how Python, SQL, and Power BI can be combined to transform raw retail sales data into meaningful business insights through data cleaning, SQL analysis, and interactive visualizations.

---

# 👤 Author

**Mohammed Waseem**

Aspiring Data Analyst

### Skills

- SQL
- Python
- Power BI
- Excel
- Tableau

---

⭐ If you found this project useful, consider giving it a **Star**.
