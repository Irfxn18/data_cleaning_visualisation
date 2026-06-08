Data Cleaning & Visualization Project
Overview

This project demonstrates the complete data analysis workflow, including data cleaning, data preprocessing, exploratory data analysis (EDA), and data visualization using Python. The project uses a raw employee dataset containing missing values, duplicate records, and outliers, and transforms it into a clean dataset while generating meaningful visual insights.

Features
Handle missing values using mean and mode imputation
Detect and remove duplicate records
Identify and remove outliers using the IQR method
Perform Exploratory Data Analysis (EDA)
Generate multiple visualizations using Matplotlib and Seaborn
Export cleaned data for further analysis
Generate an analysis report automatically
Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Project Structure
Data_Cleaning_Project/
│
├── dataset.csv
├── data_cleaning_visualization.py
├── cleaned_dataset.csv
├── analysis_report.txt
├── graphs/
│   ├── department_count.png
│   ├── salary_distribution.png
│   ├── age_vs_salary.png
│   ├── experience_vs_salary.png
│   ├── salary_boxplot.png
│   ├── performance_distribution.png
│   ├── avg_salary_department.png
│   ├── correlation_heatmap.png
│   └── pairplot.png
└── README.md
Dataset Description

The dataset contains employee information such as:

Employee ID
Name
Age
Gender
Department
Experience
Salary
Performance Score

The dataset intentionally includes:

Missing values
Duplicate records
Salary outliers

to demonstrate real-world data cleaning techniques.

Data Cleaning Steps
Missing Value Treatment
Numerical columns are filled using the column mean.
Categorical columns are filled using the mode.
Duplicate Removal
Duplicate records are identified and removed.
Outlier Detection
Outliers are detected using the Interquartile Range (IQR) method.
Extreme values outside the acceptable range are removed.
Visualizations Generated
Employee Count by Department

Shows the number of employees in each department.

Salary Distribution

Displays the distribution of employee salaries.

Age vs Salary Scatter Plot

Illustrates the relationship between age and salary.

Experience vs Salary Regression Plot

Shows the correlation between experience and salary.

Salary Box Plot

Compares salary distributions across departments.

Performance Score Distribution

Visualizes employee performance score patterns.

Average Salary by Department

Displays department-wise average salary.

Correlation Heatmap

Shows relationships among numerical variables.

Pair Plot

Provides pairwise relationships among key numerical features.

Installation

Clone the repository:

git clone https://github.com/your-username/data-cleaning-visualization.git

Navigate to the project directory:

cd data-cleaning-visualization

Install required dependencies:

pip install pandas numpy matplotlib seaborn
How to Run

Run the Python script:

python data_cleaning_visualization.py

or

py data_cleaning_visualization.py
Output

After execution, the project generates:

cleaned_dataset.csv
analysis_report.txt
Multiple visualization graphs in the graphs folder
Sample Insights
Salary generally increases with experience.
Management employees have the highest average salaries.
Most employees fall within a moderate salary range.
Strong positive correlation exists between experience and salary.
Outliers significantly impact average salary calculations.
Learning Outcomes

This project helps in understanding:

Data preprocessing techniques
Missing value handling
Outlier detection and treatment
Exploratory Data Analysis (EDA)
Statistical analysis
Data visualization
Data storytelling
Python libraries used in data analytics
Future Enhancements
Interactive dashboards using Plotly or Dash
Web deployment using Streamlit
Automated PDF report generation
Machine learning prediction models
Real-time data integration

Author
Syed Abdul Irfan

Computer Science Student | Python Developer | Data Analytics Enthusiast

⭐ If you found this project useful, consider giving the repository a star.
