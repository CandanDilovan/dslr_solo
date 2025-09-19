import pandas as pd
from load_csv import load
import matplotlib.pyplot as plt
import sys


def main(path: str):
    df = load(path)
    house_colors = {
        "Gryffindor": "red",
        "Slytherin": "green",
        "Ravenclaw": "blue",
        "Hufflepuff": "yellow"
    }

    num_col = df.select_dtypes(include=['float64']).reset_index()
    c_df = pd.concat([df["Hogwarts House"].reset_index(), num_col], axis=1)
    c_df = c_df.drop(columns="index").set_index("Hogwarts House")
    fig = plt.figure(figsize=(20, 10))
    for x in range(0, len(c_df.columns)):
        ax = plt.subplot(3, 5, x + 1)
        col = c_df.columns[x]
        histogram(ax, col, house_colors, c_df)
    legend(ax, fig)
    plt.tight_layout()
    plt.show()


def legend(ax: plt.Axes, fig):
    handle, label = ax.get_legend_handles_labels()
    fig.legend(
        handle, label,
        loc='lower right',
        bbox_to_anchor=(0.95, 0.05),
        fontsize=12
    )


def histogram(ax: plt.Axes, col: str, house_colors: dict, c_df: pd.DataFrame):
    for house in house_colors:
        house_loc = c_df.loc[house]
        ax.hist(
            house_loc[col], alpha=0.5, label=house,
            color=house_colors[house],
            )
        ax.set_title(col)


if __name__ == '__main__':
    main(sys.argv[1])
