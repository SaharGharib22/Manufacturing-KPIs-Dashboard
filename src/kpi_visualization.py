

import matplotlib.pyplot as plt
import seaborn as sns

def plot_kpi_group(df, title, save_path=None):
    df_long = df.melt(var_name="KPI", value_name="Value")
    plt.figure(figsize=(10,5))
    sns.barplot(x="KPI", y="Value", data=df_long)
    plt.xticks(rotation=45)
    plt.title(title)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path)
    plt.show()
