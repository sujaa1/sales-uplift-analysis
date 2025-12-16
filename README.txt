Project Title: Discount Effectiveness and Sales Uplift Analysis

Description:
This project analyzes how discounts affect sales uplift using data mining techniques such as clustering, classification, and association rule mining. The workflow includes data preprocessing, modeling, pattern mining, uplift analysis, and visualization to understand customer purchase behavior under discounts.

Project Folder: DWDM

Files Description

Datasets:

zepto_v1.xlsx – Original raw dataset.

cleaned_zepto_v1.xlsx – Cleaned dataset after preprocessing.

zepto-cleaned_data.xlsx – Normalized dataset after preprocessing.

zepto_clustered_data.xlsx – Dataset after clustering process.

zepto_DT_predictions.xlsx – Classification results using Decision Tree.

zepto_pattern_analysis.xlsx – Pattern mining results.

zepto_association_rule.xlsx – Association rule mining results using Apriori.

zepto_uplift_model.xlsx – Final model output showing sales uplift results.

Python Scripts:

project.py – Data cleaning, normalization, and feature engineering.

project2.py – Clustering implementation (K-Means).

project3.py – Classification using Decision Tree.

project4.py – Association rule mining (Apriori algorithm).

project5.py – Pattern analysis and uplift model integration.

project6.py – Visualization of all results and final dashboard/report generation.

Software Requirements

Python 3.10 or above

VS Code or any Python IDE

Python Libraries:
pandas, numpy, scikit-learn, mlxtend, matplotlib, plotly, dash

Install missing libraries using pip install library_name.

Steps to Run the Project

Prepare Environment:

Place all dataset files (zepto_v1.xlsx and others) inside the DWDM folder.

Ensure Python 3.10+ is installed.

Open the DWDM folder in VS Code (or your preferred IDE).

Data Preprocessing:

Run project.py to clean, normalize, and preprocess the data.

Output: cleaned_zepto_v1.xlsx.

Clustering Analysis:

Run project2.py to perform K-Means clustering on the preprocessed data.

Output: zepto_clustered_data.xlsx.

Classification:

Run project3.py to apply Decision Tree classification on the dataset.

Output: zepto_DT_predictions.xlsx.

Association Rule Mining:

Run project4.py to perform Apriori association rule mining.

Output: zepto_association_rule.xlsx.

Pattern and Uplift Analysis:

Run project5.py to analyze patterns and calculate sales uplift.

Output: zepto_uplift_model.xlsx and zepto_pattern_analysis.xlsx.

Visualization and Reporting:

Run project6.py to visualize results and generate final dashboard/report.

Output: Dashboard charts, KPI graphs, and graphical summaries of discount effectiveness.

Instructions for Replication

Ensure all dataset files are inside the DWDM folder.

Run Python scripts in the following order:
project.py → project2.py → project3.py → project4.py → project5.py → project6.py.

After completing all steps, open the final outputs:

zepto_uplift_model.xlsx – Main results.

zepto_pattern_analysis.xlsx – Pattern analysis results.

Dashboard from project6.py – Graphical visualization of insights.

Analyze and interpret the results for insights into discount effectiveness and sales uplift.

Team Contributions

Student A: Data Preprocessing – Cleaning, normalization, feature engineering.

Student B: Modeling – Clustering, classification, and Apriori rule mining.

Student C: Visualization – Dashboard UI, report writing, Tableau integration.

This README ensures anyone can replicate the project step by step without missing files or dependencies.