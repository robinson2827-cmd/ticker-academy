#!/usr/bin/env python3
"""Rebuild market-data.js from the public sources cited in the footer.

Usage: python3 scripts/build-market-data.py SRC_DIR > market-data.js
SRC_DIR must hold apple.csv, stock.csv and spm.csv (see README for URLs).
"""
import csv, json, sys, os

src = sys.argv[1]
def rows(name): return list(csv.DictReader(open(os.path.join(src, name))))
def r2(x): return round(float(x), 2)

a = rows('apple.csv')
aapl = {'d': [x['Date'] for x in a], 'o': [r2(x['AAPL.Open']) for x in a], 'h': [r2(x['AAPL.High']) for x in a],
        'l': [r2(x['AAPL.Low']) for x in a], 'c': [r2(x['AAPL.Close']) for x in a],
        'v': [round(float(x['AAPL.Volume']) / 1e6, 1) for x in a]}
s = [x for x in rows('stock.csv') if x['Date'] <= '2013-12-31']
spx = {'d': [x['Date'] for x in s], 'c': [r2(x['GSPC']) for x in s]}
m = [x for x in rows('spm.csv') if x['Date'] >= '1950-01']
spm = {'d': [x['Date'][:7] for x in m], 'n': [r2(x['SP500']) for x in m], 'r': [round(float(x['Real Price']), 2) for x in m],
       'i': [round(float(x['Long Interest Rate']), 2) for x in m]}
hdr = '''/* Historical market data for Ticker Academy chart exercises. Education only.
 Apple daily OHLCV, Feb 2015 to Feb 2017: plotly/datasets finance-charts-apple.csv (originally Yahoo Finance).
 S&P 500 daily closes, 2007 to 2013: plotly/datasets stockdata.csv.
 S&P 500 monthly price, inflation-adjusted price (Dec 2026 dollars) and 10-year Treasury yield since 1950: Robert Shiller via datasets/s-and-p-500. */
'''
sys.stdout.write(hdr + 'window.MD=' + json.dumps({'aapl': aapl, 'spx': spx, 'spm': spm}, separators=(',', ':')) + ';\n')
