"""Rebuild a privacy-preserving snapshot from the original local Power BI report."""
from pathlib import Path
import csv
import sys
from pbixray import PBIXRay
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
END = pd.Timestamp('2011-12-09')

def check(ok, message):
    if not ok:
        raise ValueError(message)

def aggregate(path):
    model = PBIXRay(path)
    lines = model.get_table('Sheet1')
    fields = ['Customer_ID', 'Invoice', 'InvoiceDate', 'Price', 'Quantity',
              'Revenue', 'Segment', 'IsChurned', 'Recency', 'Frequency', 'Monetary']
    check(not lines[fields].isna().any().any(), 'Missing values in required fields')
    check(lines.InvoiceDate.max().normalize() == END, 'Unexpected snapshot date')
    check(((lines.Price * lines.Quantity - lines.Revenue).abs() < .005).all(),
          'Line revenue disagrees with unit price times quantity')
    lines['pence'] = (100 * lines.Revenue).round().astype('int64')
    check(((100 * lines.Revenue - lines.pence).abs() < 1e-5).all(), 'Sub-penny line value')
    by_id = lines.groupby('Customer_ID')
    labels = ['Segment', 'IsChurned', 'Recency', 'Frequency', 'Monetary']
    check(by_id[labels].nunique().eq(1).all().all(), 'Inconsistent customer labels')
    customers = by_id.agg(segment=('Segment','first'), inactive=('IsChurned','first'),
        last=('InvoiceDate','max'), recency=('Recency','first'), value=('pence','sum'),
        monetary=('Monetary','first'), invoices=('Invoice','nunique'), freq=('Frequency','first'))
    days = (END - customers['last'].dt.round('s').dt.normalize()).dt.days
    check(days.eq(customers.recency).all(), 'Recency check failed')
    check(days.ge(90).eq(customers.inactive).all(), 'Inactivity check failed')
    check(customers.value.eq((customers.monetary * 100).round()).all(), 'Value check failed')
    mismatches = customers.invoices.ne(customers.freq).sum()
    print(f'{len(lines):,} lines | {len(customers):,} customers | {mismatches} frequency mismatch(es)')
    print('Using stored segment labels. Frequency exceptions require upstream review.')
    rows = []
    for (segment, flag), group in customers.groupby(['segment','inactive']):
        rows.append([segment, int(flag), len(group), int(group.value.sum()),
                     int(group.recency.min()), int(group.recency.max())])
    check(len(rows)==8 and min(row[2] for row in rows)>=100, 'Review groups before export')
    with (ROOT/'data'/'snapshot.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(['segment','inactive','customers','revenue_pence','min_days','max_days'])
        writer.writerows(rows)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python analysis/aggregate.py /path/to/local.pbix')
    aggregate(sys.argv[1])
