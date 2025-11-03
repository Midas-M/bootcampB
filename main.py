import pandas as pd
import plotly.express as px




def main():
    data_path = "sample_data/students.csv"
    df = pd.read_csv(data_path)

    print("Student grade data:")
    print(df.to_string(index=False))

    # Show descriptive statistics for the grade distribution
    stats = df["grade"].describe()
    print("\nGrade statistics:")
    print(stats.to_string())


    fig = px.bar(df,
                x="name",
                y="grade",
                color="section",
                title="Student Grade by section",
                text_auto= True)
    fig.update_layout(xaxis_title = "Student namde", yaxis_title = "Grade")
    fig.show()

    avg_grades = df.groupby("section")["grade"].mean()
    print("Average grades per section:\n", avg_grades)




if __name__ == "__main__":
    main()



print('test')