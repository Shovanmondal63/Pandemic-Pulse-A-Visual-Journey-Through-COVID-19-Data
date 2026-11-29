
# 🦠 Pandemic Pulse: A Visual Journey Through COVID-19 Data

## 📌 About the Project

Pandemic Pulse is a Python based data analysis and visualization project that explores the global impact of COVID-19.

The project analyzes COVID-19 cases, deaths, recoveries, testing statistics, and underlying health conditions using interactive charts, animated maps, and statistical visualizations.

## 🎯 Project Objectives

- Analyze global COVID-19 statistics.
- Compare the top 20 countries by confirmed cases.
- Understand COVID-19 distribution across continents.
- Analyze cases, deaths, recoveries, and tests in the USA.
- Visualize the global spread of COVID-19 over time.
- Identify common underlying health conditions associated with COVID-19 deaths.

## 📂 Dataset Used

This project uses three CSV datasets:

1. `covid.csv` – Country-level COVID-19 statistics.
2. `covid_grouped.csv` – Country-wise time-series data.
3. `coviddeath.csv` – US state-level COVID-19 death and condition data.

## 🛠️ Technologies & Libraries

- Python
- Pandas
- Plotly
- Plotly Express
- Plotly Graph Objects
- Matplotlib
- WordCloud
- Kaleido

## ⚙️ Data Processing Steps

1. Imported the required Python libraries.
2. Loaded all three CSV datasets using Pandas.
3. Cleaned column names and handled missing values.
4. Removed duplicate records.
5. Converted date columns into datetime format.
6. Analyzed COVID-19 statistics by country and continent.
7. Created interactive charts and animated maps.
8. Generated a word cloud of underlying health conditions.
9. Exported visualizations as JPG images.

## 📊 Project Visualizations

### 1. Top 20 Countries Overview

![Overview](pandemic-pulse-visuals/01_bar_overview.jpg)

### 2. Continental Bubble Chart

![Continental Bubble](pandemic-pulse-visuals/02_bubble_continent.jpg)

### 3. Country-Wise Bubble Chart

![Country Bubble](pandemic-pulse-visuals/03_bubble_country.jpg)

### 4. Top 20 Infected Countries

![Top Countries](pandemic-pulse-visuals/04_bar_top_countries.jpg)

### 5. USA COVID-19 Breakdown

![USA Donut](pandemic-pulse-visuals/05_pie_usa.jpg)

### 6. Animated Global Maps

**Confirmed Cases**

![Confirmed Map](pandemic-pulse-visuals/06_map_confirmed.jpg)

**COVID-19 Deaths**

![Deaths Map](pandemic-pulse-visuals/07_map_deaths.jpg)

**Recovered Cases**

![Recovered Map](pandemic-pulse-visuals/08_map_recovered.jpg)

### 7. COVID-19 Death Conditions Word Cloud

![Word Cloud](pandemic-pulse-visuals/09_wordcloud.jpg)

## 💡 Key Insights

- The USA, Brazil, and India were among the countries with the highest reported COVID-19 cases.
- Countries with higher testing capacity generally reported more confirmed cases.
- North America and Europe experienced substantial pandemic impacts.
- Influenza/Pneumonia, Respiratory Failure, Hypertensive Diseases, and Diabetes appeared frequently among the underlying conditions in the analyzed US dataset.

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shovanmondal63/Pandemic-Pulse-A-Visual-Journey-Through-COVID-19-Data.git
```

### Step 2: Open the Project Folder

```bash
cd Pandemic-Pulse
```

### Step 3: Install Required Libraries

```bash
pip install pandas plotly matplotlib wordcloud kaleido
```

### Step 4: Run the Python File

```bash
python covid.py
```

**Note:** Keep all three CSV datasets and the Python file in the correct project directory.

## 🏁 Conclusion

Pandemic Pulse demonstrates how Python-based data analysis and visualization can transform raw healthcare data into meaningful insights.

By combining interactive charts, animated geographical maps, and statistical visualizations, this project provides a comprehensive overview of the global COVID-19 pandemic.

## 👨‍💻 Author

**Shovon Mondal**

BCA Student | Python & Data Analysis Enthusiast

---

⭐ If you find this project useful, don't forget to give this repository a star!
