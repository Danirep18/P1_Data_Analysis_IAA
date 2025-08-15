import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

#retrieve general, rows, cols, datatypes, nulls

#This line extracts data (in general) from the .csv white wine dataset
print("Dataset: White Wine (in general)\n\n")
spotifydata = pd.read_csv('P1_Data_Analysis/Datasets/Spotify Dataset/spotify_history.csv', sep=',')

#This line extracts the number of rows and columns in the dataset
print("Number of rows and columns:\n\n")
print(spotifydata.shape)

#This line extracts the column names and their data types
print("Column names and their data types:\n\n")
print(spotifydata.columns.tolist())
print(spotifydata.dtypes)


#This line extracts info about values in the dataset
print("Info about values in the dataset:\n\n")
print(spotifydata.info())

#This line tries to describe the info in the dataset
print("Description of the dataset:\n\n")
print(spotifydata.describe())


#This line describes the null values in the dataset
print("Null values in the dataset:\n\n")
print(spotifydata.isnull().sum())

#Displaying the data

# 1. Histograms for all numerical columns
spotifydata.hist(bins=15, edgecolor='black', figsize=(15, 10))
plt.suptitle('Histograms of Numerical Features')
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()

# Preguntar si desea ver el balance de clases de una column categórica
show_balance = input("Show balance of classes of single category? (y/n): ").lower()

if show_balance == 'y':
    print("Available cols(Categoric objects):")
    cat_columns = spotifydata.select_dtypes(include=['object']).columns.tolist()
    print(cat_columns)

    column = input("Enter column name: ")

    if column in cat_columns:
        class_count = spotifydata[column].value_counts()
        total = class_count.sum()
        print(f"\nBalance of classes in the col '{column}':\n")
        print(class_count)

        #Save memory and avoid crash for too many categories
        max_display = 50
        if len(class_count) > max_display:
            print(f"\nCol has {len(class_count)} categories. Show all can consume high memory.")
            ok = input(f"Show top {max_display}categories by rfequency? (y/n): ").lower()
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
            plt.xlabel(column)
            plt.ylabel("Registers")
            plt.title(f"Classes distribution in'{column}'")

            #Show percentage on top of bars
            for i, row in df_count.iterrows():
                plt.text(i, row['count'], f"{row['percentage']:.1f}%", 
                         ha='center', va='bottom', fontsize=9, color='black')

            plt.tight_layout()
            plt.show()
        except Exception as e:
            print("Error plotting in seaborn", e)
            print("Matplotlib will be tried.")
            try:
                plt.figure(figsize=(10, 6))
                bars = plt.bar(df_count[column].astype(str), df_count['count'], color=plt.cm.viridis(range(len(df_count))))
                plt.xticks(rotation=45, ha='right')
                plt.xlabel(column)
                plt.ylabel("Registers")
                plt.title(f"Classes distribution in '{column}' (matplotlib)")

                for bar, pct in zip(bars, df_count['percentage']):
                    height = bar.get_height()
                    plt.text(bar.get_x() + bar.get_width()/2, height, f'{pct:.1f}%', ha='center', va='bottom', fontsize=9, color='black')

                plt.tight_layout()
                plt.show()
            except Exception as e2:
                print("Visualization failed", e2)
    else:
        print(f"Col '{column}'not found")
else:
    print("Cancelled")
