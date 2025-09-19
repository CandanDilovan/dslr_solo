import pandas as pd
import matplotlib.pyplot as plt
from load_csv import load
from describe import describe
from histogram import histogram


def main():
    df_train = load("datasets/dataset_train.csv")
    df_train = df_train.dropna()
    histogram(df_train)
    # describe(df_train)


if __name__ == "__main__":
    main()
