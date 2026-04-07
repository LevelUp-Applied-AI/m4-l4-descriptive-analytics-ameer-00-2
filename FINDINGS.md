# Student Performance Analysis Report - Hashemite Technical University

## 1. Executive Summary
This report summarizes the Exploratory Data Analysis (EDA) conducted on the student performance dataset containing approximately 2,000 records. The goal was to identify key factors influencing academic success and validate them using statistical methods.

## 2. Data Quality & Cleaning
- **Shape:** The dataset consists of 2,000 rows and 10 columns.
- **Missing Values:** `commute_minutes` had ~10% missing values which were imputed using the median. `study_hours_weekly` had ~5% missing values, and those rows were removed to ensure analysis integrity.
- **Distributions:** GPA is left-skewed, indicating high overall performance among students.

## 3. Key Findings
- **Study Habits:** There is a moderate positive correlation between weekly study hours and GPA, proving that effort directly impacts results.
- **Internships:** Students with internships show significantly higher GPAs compared to those without.
- **Departmental Differences:** GPA distributions are relatively consistent across Biology, Business, Computer Science, Engineering, and Mathematics.

## 4. Statistical Results
- **Hypothesis 1 (Internships):** A t-test was conducted, resulting in a t-statistic of 13.56 and a p-value of 3.68e-40. This confirms the significant impact of internships.
- **Hypothesis 2 (Scholarships):** A Chi-Square test yielded a p-value of 0.30, suggesting that scholarship distribution is independent of the department.

## 5. Recommendations
1. **Expand Internship Programs:** Since internships are strongly linked to higher GPAs, the university should partner with more local industries.
2. **Study Hour Workshops:** Implement time management sessions for students reporting low study hours.
3. **Commute Support:** Investigate if long commute times affect specific student groups and provide transport solutions.

*Note: Visualizations can be found in the output/ directory.*