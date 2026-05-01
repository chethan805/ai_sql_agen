import matplotlib.pyplot as plt

def generate_chart(df):
    if df.shape[1] >= 2:
        df.plot(kind="bar")
        plt.tight_layout()
        return plt
    return None