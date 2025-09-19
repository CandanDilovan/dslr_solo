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
    fig = plt.figure(figsize=(29, 18))
    index = 1
    for x in range(len(c_df.columns)):
        for y in range(x + 1, len(c_df.columns)):
            ax = plt.subplot(9, 9, index)
            col = [c_df.columns[x], c_df.columns[y]]
            tick(col, x, y, ax)
            scatter(ax, col, house_colors, c_df)
            index += 1
    legend(ax, fig)
    plt.tight_layout()
    plt.subplots_adjust(wspace=0.01, hspace=0.01)
    plt.show()


def tick(col: dict, x: int, y: int, ax: plt.Axes):
    if x == 12:
        ax.set_xlabel(col[1])
    else:
        ax.tick_params(labelbottom=False, bottom=False)

    if y == 0:
        ax.set_ylabel(col[0])
    else:
        ax.tick_params(labelleft=False, left=False)


def legend(ax: plt.Axes, fig):
    handle, label = ax.get_legend_handles_labels()
    fig.legend(
        handle, label,
        loc='lower right',
        bbox_to_anchor=(0.95, 0.05),
        fontsize=8
    )


def scatter(ax: plt.Axes, col: str, house_colors: dict, c_df: pd.DataFrame):
    for house in house_colors:
        house_loc = c_df.loc[house]
        ax.scatter(
            house_loc[col[1]], house_loc[col[0]],
            alpha=0.5, label=house,
            color=house_colors[house]
        )


if __name__ == '__main__':
    main(sys.argv[1])
