import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation

STUDENT_ID = "0962"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_dataset():

    try:

        base_dir = os.path.dirname(os.path.abspath(__file__))

        file_path = os.path.join(
            base_dir,
            "data",
            "dataset_original.csv"
        )

        df = pd.read_csv(file_path)

        print("\nDataset loaded successfully.")
        print("Dataset Shape:", df.shape)

        return df

    except FileNotFoundError:

        print("\nERROR: dataset_original.csv not found inside data folder.")
        return None

def validate_dataset(df):

    print("\n================================================")
    print("DATASET VALIDATION")
    print("================================================")

    print("\nMissing Values Per Column:")
    print(df.isnull().sum())

def clean_dataset(df):

    try:

        print("\nCleaning dataset...")

        df = df.drop_duplicates()

        numeric_columns = df.select_dtypes(include=np.number).columns

        for column in numeric_columns:

            mean_value = df[column].mean()

            df[column] = df[column].fillna(mean_value)

        if (
            "Number_of_Fins" in df.columns and
            "Number_of_Channels" in df.columns
        ):

            df = df[
                (df["Number_of_Fins"] >= int(STUDENT_ID[1])) &
                (df["Number_of_Channels"] >= int(STUDENT_ID[2]))
            ]

        print("Dataset cleaned successfully.")
        print("Cleaned Dataset Shape:", df.shape)

        return df

    except Exception as e:

        print("Cleaning Error:", e)
        return df

def save_cleaned_dataset(df):

    try:

        base_dir = os.path.dirname(os.path.abspath(__file__))

        save_path = os.path.join(
            base_dir,
            "data",
            "dataset_cleaned.csv"
        )

        df.to_csv(save_path, index=False)

        print("\nCleaned dataset saved successfully.")

    except Exception as e:

        print("Saving Error:", e)

def descriptive_statistics(df):

    print("\n================================================")
    print("DESCRIPTIVE STATISTICS")
    print("================================================")

    numeric_columns = df.select_dtypes(include=np.number).columns

    for column in numeric_columns:

        data = df[column]

        mean_value = np.mean(data)
        median_value = np.median(data)
        std_value = np.std(data)
        variance_value = np.var(data)

        print(f"\nCOLUMN: {column}")
        print(f"Mean: {mean_value:.4f}")
        print(f"Median: {median_value:.4f}")
        print(f"Standard Deviation: {std_value:.4f}")
        print(f"Variance: {variance_value:.4f}")

def distribution_analysis(df):

    print("\n================================================")
    print("DISTRIBUTION ANALYSIS")
    print("================================================")

    numeric_columns = df.select_dtypes(include=np.number).columns

    for column in numeric_columns:

        skewness = df[column].skew()

        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)

        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outliers = df[
            (df[column] < lower_bound) |
            (df[column] > upper_bound)
        ]

        print(f"\nCOLUMN: {column}")
        print(f"Skewness: {skewness:.4f}")
        print(f"Outliers Detected: {len(outliers)}")

def correlation_analysis(df):

    print("\n================================================")
    print("CORRELATION ANALYSIS")
    print("================================================")

    correlation_matrix = df.corr(numeric_only=True)

    print(correlation_matrix)

    return correlation_matrix

def comparative_analysis(df):

    print("\n================================================")
    print("COMPARATIVE ANALYSIS")
    print("================================================")

    if (
        "Number_of_Fins" in df.columns and
        "Reynolds_Number" in df.columns
    ):

        low_fins = df[df["Number_of_Fins"] < 20]
        high_fins = df[df["Number_of_Fins"] >= 20]

        if len(low_fins) > 0:
            low_mean = np.mean(low_fins["Reynolds_Number"])
        else:
            low_mean = 0

        if len(high_fins) > 0:
            high_mean = np.mean(high_fins["Reynolds_Number"])
        else:
            high_mean = 0

        print("\nAverage Reynolds Number")
        print(f"Low Fins Group: {low_mean:.4f}")
        print(f"High Fins Group: {high_mean:.4f}")

def create_static_graphs(df, correlation_matrix):

    print("\nGenerating static graphs...")

    if "Reynolds_Number" in df.columns:

        plt.figure(figsize=(8, 5))

        plt.hist(df["Reynolds_Number"], bins=20)

        plt.title("Histogram of Reynolds Number")
        plt.xlabel("Reynolds Number")
        plt.ylabel("Frequency")

        plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "histogram_reynolds.png"
    )
)

        plt.close()

    if (
        "Inlet_Velocity" in df.columns and
        "Reynolds_Number" in df.columns
    ):

        plt.figure(figsize=(8, 5))

        plt.scatter(
            df["Inlet_Velocity"],
            df["Reynolds_Number"]
        )

        plt.title("Velocity vs Reynolds Number")
        plt.xlabel("Inlet Velocity")
        plt.ylabel("Reynolds Number")

        plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "scatter_velocity_reynolds.png"
    )
)

        plt.close()

    if "Coolant_Temperature" in df.columns:

        plt.figure(figsize=(8, 5))

        plt.boxplot(df["Coolant_Temperature"])

        plt.title("Coolant Temperature Distribution")

        plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "boxplot_temperature.png"
    )
)

        plt.close()

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "correlation_heatmap.png"
    )
)

    plt.close()

    print("Static graphs saved successfully.")

def animation_one(df):

    print("\nGenerating Animation 1...")

    if (
        "Inlet_Velocity" not in df.columns or
        "Reynolds_Number" not in df.columns
    ):
        return

    x = df["Inlet_Velocity"].values[:100]
    y = df["Reynolds_Number"].values[:100]

    fig, ax = plt.subplots(figsize=(8, 5))

    line, = ax.plot([], [])

    ax.set_xlim(min(x), max(x))
    ax.set_ylim(min(y), max(y))

    ax.set_title("Animated Reynolds Number Trend")
    ax.set_xlabel("Inlet Velocity")
    ax.set_ylabel("Reynolds Number")

    def update(frame):

        line.set_data(x[:frame], y[:frame])

        return line,

    animation = FuncAnimation(
        fig,
        update,
        frames=len(x),
        interval=50
    )

    animation.save(
    os.path.join(
        OUTPUT_DIR,
        "animation_reynolds.gif"
    ),
    writer="pillow"
)

    plt.close()

    print("Animation 1 saved successfully.")

def animation_two(df):

    print("\nGenerating Animation 2...")

    if "Coolant_Temperature" not in df.columns:
        return

    temperature = df["Coolant_Temperature"].values[:100]

    fig, ax = plt.subplots(figsize=(8, 5))

    n = min(10, len(temperature))

    bars = ax.bar(range(n), temperature[:n])

    ax.set_title("Animated Coolant Temperature")

    def update(frame):

        for i, bar in enumerate(bars):

            if i + frame < len(temperature):

                bar.set_height(
                    temperature[i + frame]
                )

        return bars

    animation = FuncAnimation(
        fig,
        update,
        frames=50,
        interval=100
    )

    animation.save(
    os.path.join(
        OUTPUT_DIR,
        "animation_temperature.gif"
    ),
    writer="pillow"
)

    plt.close()

    print("Animation 2 saved successfully.")

def main():

    print("\n================================================")
    print("ENGINEERING DATA SYSTEMS PIPELINE")
    print("================================================")

    df = load_dataset()

    if df is None:
        return

    cleaned_df = clean_dataset(df)

    validate_dataset(cleaned_df)

    save_cleaned_dataset(cleaned_df)

    descriptive_statistics(cleaned_df)

    distribution_analysis(cleaned_df)

    correlation_matrix = correlation_analysis(cleaned_df)

    comparative_analysis(cleaned_df)

    create_static_graphs(
        cleaned_df,
        correlation_matrix
    )

    animation_one(cleaned_df)

    animation_two(cleaned_df)

    print("\n================================================")
    print("PIPELINE EXECUTION COMPLETE")
    print("================================================")

if __name__ == "__main__":
    main()