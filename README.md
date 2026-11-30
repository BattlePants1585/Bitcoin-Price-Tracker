Name: Hunter Fuzetto


#Live Bitcoin Price Tracker

## Project Overview
This project was created for CS 3080 Python Programming at the University of Colorado Colorado Springs.

The program retrieves live Bitcoin prices from the Coinbase API and displays them on a real-time graph using Matplotlib.

## Features
- Live Bitcoin price updates every five seconds.
- Automatically updating line graph.
- Current, highest, lowest, and average prices.
- Automatic CSV data logging.
- Object-oriented programming using the BitcoinTracker class.
- Error handling for connection issues.
- Offline demonstration mode using simulated data.

## Installation

Install the required Python packages:

```bash
pip install requests matplotlib
```

## Running the Program

To start the live Bitcoin tracker:

```bash
python BitcoinTracker.py
```

To run the offline demonstration mode:

```bash
python BitcoinTracker.py --demo
```

To change the update interval:

```bash
python BitcoinTracker.py --interval 10
```

## Project Files

- `BitcoinTracker.py` — Main Python program.
- `bitcoin_prices.csv` — Recorded Bitcoin price data.
- `BitcoinTracker_Presentation.pptx` — Semester project presentation.

## Technologies Used

- Python
- Matplotlib
- Requests
- Coinbase API
- CSV
- Argparse

## Author

Hunter Fuzetto  
University of Colorado Colorado Springs  
CS 3080 — Python Programming
