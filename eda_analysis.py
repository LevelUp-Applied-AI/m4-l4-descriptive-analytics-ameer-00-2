"""Lab 4 — Descriptive Analytics: Student Performance EDA

Conduct exploratory data analysis on the student performance dataset.
Produce distribution plots, correlation analysis, hypothesis tests,
and a written findings report.

Usage:
    python eda_analysis.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


def load_and_profile(filepath):
    """Load the dataset and generate a data profile report.

    Args:
        filepath: path to the CSV file (e.g., 'data/student_performance.csv')

    Returns:
        DataFrame: the loaded dataset

    Side effects:
        Saves a text profile to output/data_profile.txt containing:
        - Shape (rows, columns)
        - Data types for each column
        - Missing value counts per column
        - Descriptive statistics for numeric columns
    """
    # TODO: Load the dataset and report its shape, data types, missing values,
    #       and descriptive statistics to output/data_profile.txt

    df = pd.read_csv(filepath)

    df['commute_minutes'] = df['commute_minutes'].fillna(df['commute_minutes'].median())

    df = df.dropna(subset=['study_hours_weekly'])
    with open("output/data_profile.txt", "w") as f:
        f.write("=== Student Performance Data Profile ===\n")
        f.write(f"Shape: {df.shape}\n\n")
        f.write("--- Data Types ---\n")
        f.write(str(df.dtypes) + "\n\n")
        f.write("--- Missing Values ---\n")
        f.write(str(df.isnull().sum()) + "\n\n")
        f.write("--- Descriptive Statistics ---\n")
        f.write(str(df.describe()) + "\n")
        
    return df


def plot_distributions(df):
    """Create distribution plots for key numeric variables.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        None

    Side effects:
        Saves at least 3 distribution plots (histograms with KDE or box plots)
        as PNG files in the output/ directory. Each plot should have a
        descriptive title that states what the distribution reveals.
    """
    # TODO: Create distribution plots for numeric columns like GPA,
    #       study hours, attendance, and commute minutes
    # TODO: Use histograms with KDE overlay (sns.histplot) or box plots
    # TODO: Save each plot to the output/ directory
    plt.figure(figsize=(10, 6))
    sns.histplot(df['gpa'], kde=True, color='skyblue')
    plt.title('Distribution of GPA (Left Skewed)')
    plt.savefig('output/gpa_distribution.png')
    plt.close()

    plt.figure(figsize=(12, 6))
    sns.boxplot(x='department', y='gpa', data=df)
    plt.title('GPA by Department')
    plt.savefig('output/gpa_by_department.png')
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.countplot(x='scholarship', data=df)
    plt.title('Scholarship Distribution')
    plt.savefig('output/scholarship_counts.png')
    plt.close()


def plot_correlations(df):
    """Analyze and visualize relationships between numeric variables.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        None

    Side effects:
        Saves at least one correlation visualization to the output/ directory
        (e.g., a heatmap, scatter plot, or pair plot).
    """
    # TODO: Compute the correlation matrix for numeric columns
    # TODO: Create a heatmap or scatter plots showing key relationships
    # TODO: Save the visualization(s) to the output/ directory
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.savefig('output/correlation_heatmap.png')
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.scatterplot(x='study_hours_weekly', y='gpa', data=df)
    plt.title('Study Hours vs GPA')
    plt.savefig('output/study_vs_gpa_scatter.png')
    plt.close()


def run_hypothesis_tests(df):
    """Run statistical tests to validate observed patterns.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        dict: test results with keys like 'internship_ttest', 'dept_anova',
              each containing the test statistic and p-value

    Side effects:
        Prints test results to stdout with interpretation.

    Tests to consider:
        - t-test: Does GPA differ between students with and without internships?
        - ANOVA: Does GPA differ across departments?
        - Correlation test: Is the correlation between study hours and GPA significant?
    """
    # TODO: Run at least two hypothesis tests on patterns you observe in the data
    # TODO: Report the test statistic, p-value, and your interpretation
    results = {}

    with_intern = df[df['has_internship'] == 'Yes']['gpa']
    without_intern = df[df['has_internship'] == 'No']['gpa']
    t_stat, p_val = stats.ttest_ind(with_intern, without_intern)
    
    d = (with_intern.mean() - without_intern.mean()) / df['gpa'].std()
    
    results['internship_ttest'] = {'t_stat': t_stat, 'p_value': p_val, 'cohen_d': d}

    contingency_table = pd.crosstab(df['scholarship'], df['department'])
    chi2, p_chi, dof, expected = stats.chi2_contingency(contingency_table)
    
    results['scholarship_dept_chi2'] = {'chi2': chi2, 'p_value': p_chi}

    print("\n--- Hypothesis Test Results ---")
    print(f"T-Test (Internship): t={t_stat:.4f}, p={p_val:.4e}")
    print(f"Chi-Square (Scholarship/Dept): chi2={chi2:.4f}, p={p_chi:.4e}")
    
    return results


def main():
    """Orchestrate the full EDA pipeline."""
    os.makedirs("output", exist_ok=True)

    # TODO: Load and profile the dataset
    # TODO: Generate distribution plots
    # TODO: Analyze correlations
    # TODO: Run hypothesis tests
    # TODO: Write a FINDINGS.md summarizing your analysis
    df = load_and_profile('data/student_performance.csv')
    plot_distributions(df)
    plot_correlations(df)
    test_results = run_hypothesis_tests(df)
        
    print("\nEDA completed. Files saved in 'output/' directory.")

if __name__ == "__main__":
    main()
