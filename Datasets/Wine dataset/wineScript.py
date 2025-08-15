import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# Load white wine data
print("Dataset: White Wine\n")
wine_data = pd.read_csv('P1_Data_Analysis/Datasets/Wine dataset/winequality-white.csv', sep=';')

#  General dataset information 
print("\nNumber of rows and columns:\n")
print(wine_data.shape)

print("\nColumn names and data types:\n")
print(wine_data.dtypes)

print("\nDataset info:\n")
print(wine_data.info())

print("\nStatistical description of the dataset:\n")
print(wine_data.describe())

print("\nNull values per column:\n")
print(wine_data.isnull().sum())

# General visualizations 

# Histograms for all numerical features
wine_data.hist(bins=15, edgecolor='black', figsize=(15, 10))
plt.suptitle('Histograms of Numerical Features', fontsize=16)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()

# Correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(wine_data.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap')
plt.show()

# Boxplots for each feature
plt.figure(figsize=(15, 10))
for i, column in enumerate(wine_data.columns[:-1]):  # Exclude 'quality'
    plt.subplot(4, 3, i+1)
    sns.boxplot(x=wine_data[column])
    plt.title(f'Boxplot: {column}')
plt.tight_layout()
plt.show()

# Class balance section

show_balance = input("Do you want to see the class balance of a categorical column? (y/n): ").lower()

if show_balance == 'y':
    
    cat_columns = wine_data.select_dtypes(include=['object', 'category']).columns.tolist()

    
    if wine_data['quality'].nunique() < 20:
        cat_columns.append('quality')

    print("\nAvailable categorical columns:\n", cat_columns)

    column = input("Enter the column name you want to analyze: ")

    if column in wine_data.columns:
        class_count = wine_data[column].value_counts().sort_index()
        total = class_count.sum()
        print(f"\nClass balance in '{column}':\n")
        print(class_count)

        max_display = 50
        if len(class_count) > max_display:
            print(f"\nColumn '{column}' has {len(class_count)} categories.")
            ok = input(f"Show only the top {max_display} most frequent? (y/n): ").lower()
            if ok == 'y':
                class_count = class_count.nlargest(max_display)
            else:
                print("Visualization cancelled.")
                raise SystemExit

        df_count = class_count.reset_index()
        df_count.columns = [column, 'count']
        df_count['percentage'] = df_count['count'] / total * 100

        try:
            plt.figure(figsize=(10, 6))
            sns.barplot(data=df_count, x=column, y='count', color='steelblue')
            plt.xticks(rotation=45, ha='right')
            plt.title(f"Class Distribution in '{column}'")
            plt.xlabel(column)
            plt.ylabel("Count")

            for i, row in df_count.iterrows():
                plt.text(i, row['count'], f"{row['percentage']:.1f}%", ha='center', va='bottom', fontsize=9)

            plt.tight_layout()
            plt.show()

        except Exception as e:
            print("Seaborn plotting failed:", e)
            print("Trying with matplotlib...")
            try:
                plt.figure(figsize=(10, 6))
                bars = plt.bar(df_count[column].astype(str), df_count['count'], color=plt.cm.viridis(range(len(df_count))))
                plt.xticks(rotation=45, ha='right')
                plt.xlabel(column)
                plt.ylabel("Count")
                plt.title(f"Class Distribution in '{column}' (matplotlib)")

                for bar, pct in zip(bars, df_count['percentage']):
                    height = bar.get_height()
                    plt.text(bar.get_x() + bar.get_width()/2, height, f'{pct:.1f}%', ha='center', va='bottom', fontsize=9)

                plt.tight_layout()
                plt.show()

            except Exception as e2:
                print("Both seaborn and matplotlib plotting failed:", e2)

    else:
        print(f"The column '{column}' was not found in the dataset.")
else:
    print("Class balance visualization skipped by user.")
