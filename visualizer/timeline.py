import matplotlib.pyplot as plt

def plot_hits(timestamps):
    plt.plot(timestamps, [1]*len(timestamps), 'ro')
    plt.title("Rule Hits Over Time")
    plt.xlabel("Time")
    plt.ylabel("Hits")
    plt.show()