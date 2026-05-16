# FLU-01: PIPE FRICTION LOSS & TURBULENCE

## Student Information

- Author: Kristine Cassandra T. Cacapit
- Student ID: TUPM-25-0962  
- Project: Engineering Data Systems Pipeline 

---

## Project Overview

This project is an Engineering Data Systems (EDS) pipeline developed to process, analyze, and visualize a liquid cooling topology dataset.  
It performs:
- Load and validate raw datasets  
- Clean data (handle duplicates, missing values, and apply filters based on STUDENT_ID)  
- Generate descriptive statistics and distribution analysis  
- Perform correlation and comparative analysis  
- Create static graphs (histograms, scatter plots, boxplots, heatmaps)  
- Generate animated visualizations (.gif format)  

---

## Features
### Data Processing
- Load dataset from CSV file
- Remove duplicate records
- Handle missing values using mean imputation
- Apply dataset filtering based on student ID

### Data Analysis
- Descriptive statistics (mean, median, standard deviation, variance)
- Distribution analysis (skewness and outlier detection)
- Correlation analysis between variables
- Comparative analysis of grouped data

### Outputs
- Histogram (Reynolds Number distribution)
- Scatter plot (Velocity vs Reynolds Number)
- Boxplot (Coolant Temperature distribution)
- Correlation heatmap
- Reynolds Number trend animation
- Coolant temperature animation

---

## Run Instructions
- install required libraries using "pip install -r requirements.txt"
- run program using python "main.py"
