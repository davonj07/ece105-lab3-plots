# ECE 105 Lab 3: Sensor Data Visualization

Generate publication-quality temperature sensor plots from synthetic data using NumPy and Matplotlib.

## Installation

1. Activate the `ece105` Conda environment:
   ```bash
   conda activate ece105
   ```

2. Install dependencies (NumPy and Matplotlib):
   ```bash
   conda install numpy matplotlib
   ```
   
   Or using Mamba:
   ```bash
   mamba install numpy matplotlib
   ```

## Usage

Run the script from the command line:

```bash
python generate_plots.py
```

This will generate synthetic temperature data from two sensors and create a visualization with three plots.

## Example Output

The script produces a single PNG file `sensor_analysis.png` containing a 1×3 subplot figure:

1. **Scatter Plot** (left): Temperature readings vs. time for both sensors, showing trends over the 0–10 second interval.
2. **Histogram** (center): Overlaid temperature distributions for both sensors with 30 bins, dashed mean lines, and a legend.
3. **Box Plot** (right): Side-by-side comparison of temperature quartiles, median, and outliers for each sensor.

The figure is saved at 150 DPI with tight layout for publication quality.

## AI Tools Used and Disclosure

This project was built using assistance from GitHub Copilot. All sections were tested through several rigorous test cases
to ensure project quality and accuracy.