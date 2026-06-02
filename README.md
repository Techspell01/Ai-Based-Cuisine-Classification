# Cuisine Classification & Analysis Dashboard

This project is an extension of the location-based analysis tool, specifically optimized to explore the culinary landscape of your dataset. It helps users identify popular cuisines, analyze rating distributions by food type, and uncover trends in consumer preferences.

---

## 🚀 Key Features

* **Cuisine Distribution:** Visualize the popularity of different cuisines through interactive charts.
* **Rating Correlation:** Compare how different cuisines perform in terms of aggregate customer ratings.
* **Price vs. Cuisine Analysis:** Determine which cuisines generally command higher price points.
* **Geographical Cuisine Mapping:** Filter your map view to see where specific cuisines are clustered.

---

## 🛠️ Requirements

Ensure you have the necessary environment set up:

```bash
pip install streamlit pandas plotly

```

---

## 📋 Data Schema

To ensure the analysis runs correctly, ensure your CSV file includes:

* `Cuisines`: A string of comma-separated values (e.g., "Italian, Pizza").
* `Aggregate rating`: Numerical value (0-5).
* `Price range`: Categorical or numerical price indicator.
* `City`/`Locality`: Geographical identifiers.

---

## ⚙️ Logic Overview

The classification logic follows a structured data pipeline:

1. **Exploding Data:** Since many restaurants list multiple cuisines, the application uses `df.explode()` to normalize the data so each cuisine-restaurant pair is treated as an individual record.
2. **Aggregation:** Data is grouped by the cuisine type to calculate the "weighted average" of ratings and price levels.
3. **Visualization:** It filters for top-performing cuisines to provide clear, actionable insights for market entry or expansion.

---

## 🏃‍♂️ Getting Started

1. Save the updated script as `cuisine_app.py`.
2. Run the application:
```bash
streamlit run cuisine_app.py

```


3. Upload your dataset via the sidebar.
4. Use the dropdown filters to select specific cuisines or compare multiple culinary categories.

---

## 💡 Quick Tips for Analysis

* **Data Cleaning:** Before uploading, ensure there are no extra spaces in your `Cuisines` column (e.g., `" Italian"` vs `"Italian"`), as this will cause them to be treated as different categories.
* **Filtering:** Use the sidebar to filter by `Price range` to see which cuisines offer the best value for money in a specific region.

---

Do you have a specific cuisine or region you are planning to focus your analysis on, or would you like me to help you modify the code to handle multiple-cuisine columns more effectively?
