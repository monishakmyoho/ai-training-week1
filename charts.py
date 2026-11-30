import matplotlib.pyplot as plt
import pandas as pd

# Load the dataset
df = pd.read_csv('employees.csv')
df.columns = df.columns.str.strip().str.lower()

# 1. Bar chat of average salary per department
avg_salary = df.groupby('department')['salary'].mean()

plt.figure(figsize=(8, 5))
bars =  plt.bar(
    avg_salary.index, avg_salary.values, color='skyblue', edgecolor='black'
)
plt.title('Average Salary per Department')
plt.xlabel('Department')
plt.ylabel('Average Salary')

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f'{height:,.2f}',
        ha='center',
        va='bottom',
    )

plt.tight_layout()
plt.savefig('1_avg_salary_bar.png')
plt.close()

# 2. Histogram of salaries with 5 bins
plt.figure(figsize=(8, 5))
plt.hist(df['salary'], bins=5, color='lightgreen', edgecolor='black')
plt.title('Salary Distribution (5 Bins)')
plt.xlabel('Salary')
plt.ylabel('Frequency')

plt.tight_layout()
plt.savefig('2_salary_histogram.png')
plt.close()

# 3. Scatter plot of id vs salary cloured bt department
plt.figure(figsize=(8, 5))

for dept, group in df.groupby('department'):
    plt.scatter(group['id'], group['salary'], label=dept, s=60, alpha=0.8)

plt.title('Employee ID vs Salary by Department')
plt.xlabel('Employee ID')
plt.ylabel('Salary')
plt.legend(title='Department')

plt.tight_layout()
plt.savefig('3_id_vs_salary_scatter.png')
plt.close()

# 4. Line chart of monthly sales with markers
months = ['jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(
    months,
    sales,
    marker='o',
    linestyle='-',
    color='coral',
    linewidth=2,
    markersize=8,
)
plt.title('Monthly Sales (Jan to Jun)')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('4_monthly_sales_line.png')
plt.close()

print('All 4 charts have been saved successfully!')