"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

import numpy as np
import matplotlib.pyplot as plt


def generate_data(seed):
    """Generate synthetic temperature readings and timestamps.

    Parameters
    ----------
    seed : int
        Seed used to initialize ``np.random.default_rng`` for reproducible
        synthetic data generation.

    Returns
    -------
    sensor_a : numpy.ndarray
        Array of shape (200,) containing Sensor A temperatures in C,
        sampled from a normal distribution with mean 25 and standard
        deviation 3.
    sensor_b : numpy.ndarray
        Array of shape (200,) containing Sensor B temperatures in C,
        sampled from a normal distribution with mean 27 and standard
        deviation 4.5.
    timestamps : numpy.ndarray
        Array of shape (200,) containing timestamps in seconds over the
        interval [0, 10], sampled from a uniform distribution and sorted
        in ascending order.
    """
    rng = np.random.default_rng(seed)
    n_readings = 200

    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n_readings)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n_readings)
    timestamps = np.sort(rng.uniform(0.0, 10.0, size=n_readings))

    return sensor_a, sensor_b, timestamps

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.


def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Draw a scatter plot of sensor temperature readings versus time.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Array of shape (200,) with Sensor A temperature readings in C.
    sensor_b : numpy.ndarray
        Array of shape (200,) with Sensor B temperature readings in C.
    timestamps : numpy.ndarray
        Array of shape (200,) with timestamps in seconds.
    ax : matplotlib.axes.Axes
        Existing Matplotlib Axes object to draw on. This object is modified
        in place.

    Returns
    -------
    None
        This function does not return a value; it mutates ``ax``.
    """
    ax.scatter(timestamps, sensor_a, color="blue", alpha=0.7, s=28, label="Sensor A")
    ax.scatter(timestamps, sensor_b, color="orange", alpha=0.7, s=28, label="Sensor B")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (C)")
    ax.set_title("Sensor Temperature vs Time")
    ax.legend()
    ax.grid(True, alpha=0.25)

    return None

# Create plot_histogram(sensor_a, sensor_b, ax) that draws the histogram
# from the notebook onto the given Axes object. NumPy-style docstring. 
# Modifies ax in place, returns None.


def plot_histogram(sensor_a, sensor_b, ax):
    """Draw overlaid temperature histograms for Sensor A and Sensor B.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Array of shape (200,) with Sensor A temperature readings in C.
    sensor_b : numpy.ndarray
        Array of shape (200,) with Sensor B temperature readings in C.
    ax : matplotlib.axes.Axes
        Existing Matplotlib Axes object to draw on. This object is modified
        in place.

    Returns
    -------
    None
        This function does not return a value; it mutates ``ax``.
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, color="blue", label="Sensor A")
    ax.hist(sensor_b, bins=30, alpha=0.5, color="orange", label="Sensor B")

    mean_a = np.mean(sensor_a)
    mean_b = np.mean(sensor_b)
    ax.axvline(mean_a, color="blue", linestyle="--", linewidth=2, label=f"Sensor A Mean: {mean_a:.2f} C")
    ax.axvline(mean_b, color="orange", linestyle="--", linewidth=2, label=f"Sensor B Mean: {mean_b:.2f} C")

    ax.set_xlabel("Temperature (C)")
    ax.set_ylabel("Count")
    ax.set_title("Temperature Distribution of Sensor A and Sensor B")
    ax.legend()
    ax.grid(True, alpha=0.25)

    return None

# Create plot_boxplot(sensor_a, sensor_b, ax) that draws the box plot from the notebook onto the given Axes object. 
# NumPy-style docstring. 
# Modifies ax in place, returns None.  


def plot_boxplot(sensor_a, sensor_b, ax):
    """Draw a box plot comparing Sensor A and Sensor B temperatures.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Array of shape (200,) with Sensor A temperature readings in C.
    sensor_b : numpy.ndarray
        Array of shape (200,) with Sensor B temperature readings in C.
    ax : matplotlib.axes.Axes
        Existing Matplotlib Axes object to draw on. This object is modified
        in place.

    Returns
    -------
    None
        This function does not return a value; it mutates ``ax``.
    """
    box = ax.boxplot([sensor_a, sensor_b], labels=["Sensor A", "Sensor B"], patch_artist=True)

    colors = ["blue", "orange"]
    for patch, color in zip(box["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.5)

    ax.set_ylabel("Temperature (C)")
    ax.set_title("Sensor Temperature Box Plot")
    ax.grid(True, axis="y", alpha=0.25)

    return None

# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.


def main():
    """Generate synthetic sensor data and create publication-quality plots.

    This function generates reproducible sensor data, creates a 2x2 subplot
    figure displaying scatter, histogram, and box plot visualizations, with
    the fourth cell left blank. The figure is saved as a PNG file at 150 DPI
    with tight layout.

    Returns
    -------
    None
    """
    seed = 8811
    sensor_a, sensor_b, timestamps = generate_data(seed)

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    plot_scatter(sensor_a, sensor_b, timestamps, axes[0, 0])
    plot_histogram(sensor_a, sensor_b, axes[0, 1])
    plot_boxplot(sensor_a, sensor_b, axes[1, 0])
    
    axes[1, 1].text(0.5, 0.5, "[INTENTIONALLY LEFT BLANK.]", 
                    ha="center", va="center", fontsize=12, 
                    transform=axes[1, 1].transAxes)
    axes[1, 1].axis("off")

    plt.tight_layout()
    plt.savefig("sensor_analysis.png", dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    main()