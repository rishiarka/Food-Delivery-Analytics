# Food Delivery Data Analytics System Using MongoDB

An interactive data analytics dashboard built using **MongoDB, Python, and Streamlit** to explore food delivery order data and identify patterns in restaurant performance, customer activity, cuisine preferences, order costs, and delivery operations.

## Project Overview

This project demonstrates how MongoDB can be used to store and analyse food delivery data through aggregation pipelines. The results are presented in an interactive Streamlit dashboard with key performance indicators, visualisations, filters, and automatically generated analytical insights.

## Key Features

- MongoDB-based data storage and querying.
- Restaurant performance analysis.
- Cuisine-wise order and revenue analysis.
- Customer ratings analysis.
- Weekday versus weekend comparison.
- Food preparation and delivery time analysis.
- Top 10 customer analysis.
- Interactive dashboard filters.
- KPI cards for orders, revenue, average order value, and ratings.
- Dynamic insights displayed below charts.
- Data preview and CSV export.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| MongoDB | NoSQL database |
| PyMongo | MongoDB connectivity |
| Pandas | Data manipulation |
| Matplotlib | Data visualisation |
| Streamlit | Interactive dashboard |

## Dataset

The project uses the FoodHub Order Dataset.

The dataset contains approximately **1,898 order records** and includes fields such as:

- `order_id`
- `customer_id`
- `restaurant_name`
- `cuisine_type`
- `cost_of_the_order`
- `day_of_the_week`
- `rating`
- `food_preparation_time`
- `delivery_time`

The CSV dataset is not included in this repository. Place your dataset in your local project folder and import it into MongoDB before running the application.

## MongoDB Configuration

**Database:** `food_delivery_db`

**Collection:** `orders`

**Local connection:**
`mongodb://localhost:27017`

## Project Structure

```text
Food-Delivery-Analytics/
├── app.py
├── mongodb_connection.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/rishiarka/Food-Delivery-Analytics.git
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install pymongo pandas matplotlib seaborn streamlit
```

### 4. Start MongoDB

Make sure your local MongoDB server is running.

Import the FoodHub dataset into the `food_delivery_db` database and the `orders` collection.

### 5. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

## MongoDB Aggregation Analyses

The project implements eight analytical operations:

1. Top 10 Restaurants
2. Cuisine Analysis
3. Customer Ratings
4. Weekday vs Weekend Analysis
5. Food Preparation Time Analysis
6. Delivery Time Analysis
7. Order Cost Analysis
8. Top 10 Customers

## Learning Outcomes

- Understanding NoSQL document databases.
- Implementing MongoDB aggregation pipelines.
- Connecting MongoDB with Python using PyMongo.
- Performing data analysis using Pandas.
- Building interactive dashboards using Streamlit.
- Presenting analytical findings through data visualisation.

## Future Enhancements

- Customer segmentation.
- Food demand forecasting.
- Geospatial delivery analysis.
- Cloud deployment.
- Automated data ingestion.
