import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# === Load dataset ===
print("Dataset: Animal behavior in quadrants (general info)\n")
animalsdata = pd.read_csv('P1_Data_Analysis/Datasets/Domestic animals dataset/indirectcontacta11p1.csv', sep=',')

# === General information ===
print("Number of rows and columns:\n")
print(animalsdata.shape)

print("\nColumn names and data types:\n")
print(animalsdata.columns.tolist())
print(animalsdata.dtypes)

print("\nDataset info:\n")
print(animalsdata.info())

print("\nStatistical description:\n")
print(animalsdata.describe())

print("\nNull values in dataset:\n")
print(animalsdata.isnull().sum())

# === Histograms for numeric features ===
animalsdata.hist(bins=15, edgecolor='black', figsize=(15, 10))
plt.suptitle('Histograms of Numerical Features')
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()

# === Ask user if they want to display class balance of a V column ===
show_balance = input("Show class balance for a 'V' column? (y/n): ").lower()

if show_balance == 'y':
    v_columns = [col for col in animalsdata.columns if col.startswith('V')]

    print("\nAvailable 'V' columns:")
    for i, col in enumerate(v_columns):
        print(f"{i+1}. {col}")

    try:
        selection = int(input("Enter the number of the column to analyze: "))
        if 1 <= selection <= len(v_columns):
            column = v_columns[selection - 1]
        else:
            print("Invalid selection. Cancelled.")
            exit()
    except ValueError:
        print("Invalid input. Cancelled.")
        exit()

    # === Class balance logic ===
    class_count = animalsdata[column].value_counts()
    total = class_count.sum()

    print(f"\nClass balance for '{column}':\n")
    print(class_count)

    max_display = 50
    if len(class_count) > max_display:
        print(f"\nColumn '{column}' has {len(class_count)} categories. Displaying all may consume memory.")
        ok = input(f"Show top {max_display} categories only? (y/n): ").lower()
        if ok == 'y':
            class_count = class_count.nlargest(max_display)
        else:
            print("Visualization cancelled.")
            exit()

    df_count = class_count.reset_index()
    df_count.columns = [column, 'count']
    df_count['percentage'] = df_count['count'] / total * 100

    try:
        plt.figure(figsize=(10, 6))
        sns.barplot(data=df_count, x=column, y='count', color='steelblue')
        plt.xticks(rotation=45, ha='right')
        plt.xlabel(column)
        plt.ylabel("Records")
        plt.title(f"Class Distribution in '{column}'")

        for i, row in df_count.iterrows():
            plt.text(i, row['count'], f"{row['percentage']:.1f}%", 
                     ha='center', va='bottom', fontsize=9, color='black')

        plt.tight_layout()
        plt.show()

    except Exception as e:
        print("Error with Seaborn:", e)
        print("Trying with matplotlib...")
        try:
            plt.figure(figsize=(10, 6))
            bars = plt.bar(df_count[column].astype(str), df_count['count'], color=plt.cm.viridis(range(len(df_count))))
            plt.xticks(rotation=45, ha='right')
            plt.xlabel(column)
            plt.ylabel("Records")
            plt.title(f"Class Distribution in '{column}' (matplotlib)")

            for bar, pct in zip(bars, df_count['percentage']):
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2, height, f'{pct:.1f}%', ha='center', va='bottom', fontsize=9)

            plt.tight_layout()
            plt.show()

        except Exception as e2:
            print("Visualization failed:", e2)

else:
    print("Cancelled.")
