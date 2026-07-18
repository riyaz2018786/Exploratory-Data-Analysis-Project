# Exploratory Data Analysis Project

An end-to-end data exploration pipeline built to compute statistical profiles, identify correlation strengths, and isolate performance influencing factors within a retail storefront matrix.

## Project Workflow
1. Data Generation (generate_eda_data.py): Simulates distributions for product pricing structures, active tier discounts, and customer scoring attributes to structure a retail base.
2. Data Analysis (analyze_data.py): Calculates metric descriptions, isolates feature correlation profiles, and aggregates sales performance metrics by customer rating tiers.
3. Data Visualization (visualize_eda.py): Configures cross-metric scatter maps and feature correlation heatmaps to present findings in a structured dashboard layout.

## Tech Stack
- Language: Python
- Libraries: Pandas, NumPy, Matplotlib, Seaborn

## Core Insights Generated
- Price Sensitivity: Identified an inverse correlation value of -0.64 between unit price levels and overall units sold.
- Rating Impact: Aggregated groupings confirmed that stores carrying higher average customer satisfaction metrics scale output volumes over lower-rated competitors.
