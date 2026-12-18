"""Render the README chart from segments.csv with the Python standard library."""
from pathlib import Path
from html import escape
import csv

ROOT = Path(__file__).resolve().parents[1]
with (ROOT/'data/segments.csv').open(encoding='utf-8') as f:
    groups = {row['segment']: row for row in csv.DictReader(f) if int(row['inactive_buyers'])}
navy, blue, muted = '#102842', '#0057AD', '#506478'
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="595" viewBox="0 0 1100 595" role="img" aria-labelledby="title desc">
<title id="title">Historical revenue per inactive customer by RFM segment</title>
<desc id="desc">Inactive Loyal customers averaged 2,359 pounds in earlier purchases, followed by At Risk customers at 1,932 pounds.</desc>
<rect width="1100" height="595" rx="18" fill="#f5f8fc"/>
<g font-family="Arial, Liberation Sans, sans-serif">''']
def label(x,y,s,size=21,color=navy,weight=400,anchor='start'):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(s)}</text>')
def bar(x,y,w,h,c):
    parts.append(f'<rect x="{x}" y="{y}" height="{h}" width="{w}" rx="4" fill="{c}"/>')

bar(44,36,32,8,'#f3c22d')
label(90,47,'CUSTOMER RETENTION     /     09 DEC 2011',16,blue,700)
label(44,105,'Which inactive customers spent the most per person?',37,navy,700)
label(44,146,'Average historical purchases per customer with at least 90 days of inactivity',22,muted)
label(44,211,'SEGMENT',16,muted,700)
label(270,211,'SPEND PER CUSTOMER  ·  GBP',16,muted,700)
label(1050,211,'CUSTOMERS',16,muted,700,'end')
for i,r in enumerate(sorted(groups.values(), key=lambda g:-float(g['avg_per_inactive_buyer_gbp']))):
    y = 260 + i*73
    amount = float(r['avg_per_inactive_buyer_gbp'])
    w = round(amount/2500 * 542,2)
    label(44,y+7,r['segment'],22,navy,700 if not i else 400)
    bar(270,y-17,w,34,blue if not i else '#94b8da')
    label(285+w,y+8,f'£{amount:,.0f}',22,navy,700)
    label(1050,y+7,f"{int(r['inactive_buyers']):,}",22,navy,400,'end')
bar(44,525,1012,1,'#c5d4df')
label(44,565,'Source  ·  Online Retail II, UCI  /  Power BI snapshot',18,muted)
label(1050,565,'Vivek Kadali',18,muted,700,'end')
parts.append('</g></svg>')
(ROOT/'assets/inactive-spend.svg').write_text('\n'.join(parts)+'\n', encoding='utf-8')
