"""Reproduce the published segment table from aggregate data using SQLite."""
from pathlib import Path
import csv
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
db = sqlite3.connect(':memory:')
db.execute('''CREATE TABLE snapshot (
    segment TEXT NOT NULL, inactive INTEGER CHECK(inactive IN (0,1)),
    customers INTEGER CHECK(customers > 0), revenue_pence INTEGER CHECK(revenue_pence >= 0),
    min_days INTEGER, max_days INTEGER CHECK(max_days >= min_days),
    CHECK((inactive=1 AND min_days>=90) OR (inactive=0 AND max_days<90)),
    PRIMARY KEY(segment,inactive))''')
with (ROOT / 'data/snapshot.csv').open(encoding='utf-8') as f:
    reader = csv.reader(f)
    assert next(reader) == [c[1] for c in db.execute('PRAGMA table_info(snapshot)')]
    db.executemany('INSERT INTO snapshot VALUES (?,?,?,?,?,?)', reader)
buyers, sales, quiet, quiet_sales = db.execute('''
    SELECT SUM(customers), SUM(revenue_pence), SUM(customers * inactive),
           SUM(revenue_pence * inactive) FROM snapshot''').fetchone()
assert (buyers, sales, quiet, quiet_sales) == (5881, 1737480425, 2991, 339138365)
cursor = db.execute((ROOT / 'analysis/segments.sql').read_text(encoding='utf-8'))
fields = [col[0] for col in cursor.description]
rows = cursor.fetchall()
assert len(rows) == 6 and sum(row[1] for row in rows) == buyers
loyal = dict(zip(fields, next(row for row in rows if row[0] == 'Loyal')))
assert loyal['inactive_buyers'] == 446 and loyal['inactive_revenue_gbp'] == 1052133.37
assert loyal['inactive_revenue_share_pct'] == 31.02
with (ROOT / 'data/segments.csv').open('w', encoding='utf-8', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow(fields)
    out.writerows(rows)
print(f'{buyers:,} customers | GBP {sales/100:,.2f} revenue | {quiet/buyers:.1%} inactive')
print(f"{loyal['inactive_buyers']} inactive Loyal customers | {loyal['inactive_revenue_share_pct']}% of inactive revenue")
print('Verified totals and saved data/segments.csv')
