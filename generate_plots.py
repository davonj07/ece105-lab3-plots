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