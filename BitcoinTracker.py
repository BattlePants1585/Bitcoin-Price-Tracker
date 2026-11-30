import csv
from datetime import datetime
from pathlib import Path
from statistics import mean
import random
import argparse

import requests
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.animation import FuncAnimation


class BitcoinTracker:
    API_URL = 'https://api.coinbase.com/v2/prices/BTC-USD/spot'

    def __init__(self, interval=5, demo=False):
        self.interval = interval
        self.demo = demo
        self.times = []
        self.prices = []
        filename = 'bitcoin_demo.csv' if demo else 'bitcoin_prices.csv'
        self.csv_path = Path(__file__).resolve().parent / filename
        self.session = requests.Session()
        self.fig, self.ax = plt.subplots(figsize=(11, 6))
        self.fig.subplots_adjust(left=0.12, right=0.96, bottom=0.23, top=0.73)
        self.fig.suptitle('Bitcoin Price Tracker' + (' — SIMULATED DEMO' if demo else ' — LIVE'), fontsize=19, fontweight='bold')
        self.stats = self.fig.text(0.5, 0.84, 'Collecting prices...', ha='center', va='center', fontsize=12, parse_math=False, linespacing=1.7)
        self.status = self.fig.text(0.5, 0.035, 'Starting...', ha='center', fontsize=10, color='#475569')
        self.line, = self.ax.plot([], [], color='#2563eb', marker='o', markersize=4, linewidth=2)
        self.ax.set_xlabel('Local time', labelpad=10)
        self.ax.set_ylabel('BTC price (USD)')
        self.ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
        self.ax.ticklabel_format(axis='y', style='plain', useOffset=False)
        self.ax.tick_params(axis='x', labelrotation=25)
        self.ax.grid(alpha=0.25)
        self.animation = None

    def get_btc_price(self):
        """Fetch a live price, or generate clearly labeled practice data."""
        if self.demo:
            previous = self.prices[-1] if self.prices else 60000.0
            return round(max(1, previous + random.uniform(-35, 35)), 2)
        response = self.session.get(self.API_URL, timeout=4)
        response.raise_for_status()
        price = float(response.json()['data']['amount'])
        if not 0 < price < float('inf'):
            raise ValueError('Invalid price received')
        return price

    def save_price(self, timestamp, price):
        """Append one observation without overwriting previous runs."""
        new_file = not self.csv_path.exists() or self.csv_path.stat().st_size == 0
        with self.csv_path.open('a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            if new_file:
                writer.writerow(['Timestamp', 'BTC Price (USD)'])
            writer.writerow([timestamp.isoformat(timespec='seconds'), price])

    def update(self, frame=None):
        """Collect a price, update statistics, and redraw the graph."""
        try:
            price = self.get_btc_price()
        except (requests.RequestException, ValueError, KeyError, TypeError) as error:
            self.status.set_text('Could not fetch price; retrying next update.')
            print(f'Price request failed: {error}')
            return

        timestamp = datetime.now()
        self.times.append(timestamp)
        self.prices.append(price)
        try:
            self.save_price(timestamp, price)
            self.status.set_text(f'Updated {timestamp:%H:%M:%S} | Every {self.interval}s | Saved to {self.csv_path.name}')
        except OSError as error:
            self.status.set_text('Price received, but CSV could not be saved.')
            print(f'CSV error: {error}')

        self.stats.set_text(
            f'Current: ${price:,.2f}     |     Average: ${mean(self.prices):,.2f}\n'
            f'High: ${max(self.prices):,.2f}     |     Low: ${min(self.prices):,.2f}'
        )
        # Display the most recent 60 observations; CSV retains all observations.
        self.line.set_data(self.times[-60:], self.prices[-60:])
        self.ax.relim()
        self.ax.autoscale_view()
        for label in self.ax.get_xticklabels():
            label.set_horizontalalignment('right')
        print(f'{timestamp:%H:%M:%S} | BTC: ${price:,.2f}')

    def run(self):
        """Start the live graph; close the window to stop."""
        print('SIMULATED DEMO — not live market data' if self.demo else 'Live Coinbase BTC/USD tracker')
        print(f'CSV file: {self.csv_path}')
        print('Close the chart window to stop.')
        self.update()
        self.animation = FuncAnimation(
            self.fig, self.update, init_func=lambda: (self.line,),
            interval=self.interval * 1000, cache_frame_data=False
        )
        try:
            plt.show()
        finally:
            self.session.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Live Bitcoin price tracker')
    parser.add_argument('--demo', action='store_true', help='Use simulated prices without internet')
    parser.add_argument('--interval', type=int, default=5, help='Seconds between updates (default: 5)')
    args = parser.parse_args()
    if args.interval < 1:
        parser.error('--interval must be at least 1 second')
    tracker = BitcoinTracker(interval=args.interval, demo=args.demo)
    tracker.run()
