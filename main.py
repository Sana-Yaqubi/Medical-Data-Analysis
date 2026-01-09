import numpy as np
import pandas as pd

np.random.seed(42)

data = pd.DataFrame({
    "Age": np.random.randint(18, 80, 100),
    "Gender": np.random.choice(["Male", "Female"], 100),
    "BMI": np.random.uniform(18, 40, 100),
    "Glucose": np.random.uniform(70, 200, 100),
    "BloodPressure": np.random.uniform(80, 160, 100),
    "Disease": np.random.choice(["Yes", "No"], 100)
})

print(data.head())


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


print("Medical Data Analysis Project Started")
import pandas as pd
import matplotlib.pyplot as plt

def load_data(path):
    """Load medical dataset"""
    return pd.read_csv(path)

def basic_analysis(df):
    """Perform basic data analysis"""
    print("\n--- Dataset Info ---")
    print(df.info())

    print("\n--- Statistical Summary ---")
    print(df.describe())

def plot_age_distribution(df):
    """Plot age distribution of patients"""
    plt.figure()
    df['Age'].hist()
    plt.title("Age Distribution of Patients")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

if __name__ == "__main__":
    data = load_data("patients.csv")  # sample dataset
    basic_analysis(data)
    plot_age_distribution(data)




