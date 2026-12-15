"""Print the README's 'Published vs generated' table (first and last cell of each column) from compare.csv."""
import csv

rows = list(csv.DictReader(open("compare.csv")))
letter = {f"Rabbit{i}": chr(64 + i) for i in range(1, 18)}
print("| column | cell | draw | level | k | published | generated | diff |")
print("|---|---|---:|---:|---:|---:|---:|---:|")
for col in dict.fromkeys(r["column"] for r in rows):
    sel = [r for r in rows if r["column"] == col]
    for r in (sel[0], sel[-1]):
        print(f"| {col} | {letter[col]}{r['sheet_row']} | {r['draw']} | {float(r['level']):g} | {float(r['k']):g} | "
              f"{r['published']} | {float(r['generated']):.15g} | {r['diff']} |")
