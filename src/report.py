"""Generate transparent, reproducible evaluation outputs as Markdown, JSON, CSV and SVG."""
import argparse, csv, json, sqlite3
from dataclasses import asdict
from pathlib import Path
from fulfillment import generate, validate, split, fit, probability, explain, evaluate, follow_up

ROOT=Path(__file__).resolve().parents[1]

def pct(v): return f'{100*v:.1f}%'

def generate_report(out, seed=7312026, n=480):
    out.mkdir(parents=True,exist_ok=True)
    rows=generate(n,seed);validate(rows);train,test=split(rows);weights=fit(train)
    scores=[probability(r,weights) for r in test]
    result={str(t):evaluate(test,scores,t) for t in (.35,.5,.7)}
    baseline=evaluate(test,[sum(r.actual_late for r in train)/len(train)]*len(test),.5)
    result_obj={'dataset':'synthetic','seed':seed,'rows':n,'training_rows':len(train),'held_out_rows':len(test),'thresholds':result,'majority_baseline':baseline,'model_weights':[round(w,10) for w in weights]}
    (out/'metrics.json').write_text(json.dumps(result_obj,indent=2)+'\n')
    records=[]
    for r,p in sorted(zip(test,scores),key=lambda x:x[1],reverse=True):
        records.append(dict(asdict(r),predicted_risk=f'{p:.6f}',flagged=int(p>=.5),signals='; '.join(explain(r,weights)),suggested_human_follow_up=follow_up(r)))
    with (out/'scored_holdout.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=records[0],lineterminator="\n");writer.writeheader();writer.writerows(records)
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE shipments(shipment_id TEXT PRIMARY KEY, region TEXT, partner TEXT, dispatch_age_hours INTEGER,last_event_age_hours INTEGER,missing_first_scan INTEGER,failed_attempt INTEGER,prior_partner_delay_pct INTEGER,actual_late INTEGER)')
    db.executemany('INSERT INTO shipments VALUES(?,?,?,?,?,?,?,?,?)', [tuple(asdict(r).values()) for r in rows])
    q=db.execute((ROOT/'sql/operational_kpis.sql').read_text()); header=[c[0] for c in q.description]; kpis=q.fetchall();db.close()
    with (out/'operational_kpis.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(header);w.writerows(kpis)
    chart=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="380" viewBox="0 0 920 380"><rect width="920" height="380" rx="18" fill="#f2f7f6"/><g font-family="Arial,sans-serif" fill="#142a40"><text x="36" y="42" font-size="24" font-weight="bold">Fulfillment risk: threshold trade-off</text><text x="36" y="68" font-size="15">Synthetic hold-out only | actual calculations | lower threshold means more review</text>']
    for i,(t,v) in enumerate(result.items()):
        x=36+i*293
        chart.append(f'<rect x="{x}" y="92" width="270" height="250" rx="10" fill="white" stroke="#d5e5e0"/><text x="{x+18}" y="125" font-size="19" font-weight="bold">Threshold {float(t):.0%}</text>')
        for j,(label,val) in enumerate([('Precision',v['precision']),('Recall',v['recall']),('Accuracy',v['accuracy'])]):
            y=151+j*50
            chart.append(f'<text x="{x+18}" y="{y}" font-size="14">{label}</text><text x="{x+218}" y="{y}" text-anchor="end" font-size="14" font-weight="bold">{pct(val)}</text><rect x="{x+18}" y="{y+9}" width="230" height="12" rx="4" fill="#e6eded"/><rect x="{x+18}" y="{y+9}" width="{230*val:.2f}" height="12" rx="4" fill="#18796d"/>')
        chart.append(f'<text x="{x+18}" y="318" font-size="13">{v["flagged"]} flagged · {v["fn"]} missed late</text>')
    chart.append('</g></svg>');(out/'thresholds.svg').write_text(''.join(chart)+'\n')
    lines=['# Reproducible evaluation report','','**Synthetic simulation only. Not a real-world performance claim.**','',f'Seed `{seed}` · {n} records · {len(train)} training, {len(test)} held out.','', '## Decision threshold comparison','','| Threshold | Review queue | Accuracy | Precision | Recall | False alerts | Missed late |','|---:|---:|---:|---:|---:|---:|---:|']
    for t,v in result.items():lines.append(f'| {float(t):.0%} | {v["flagged"]} | {pct(v["accuracy"])} | {pct(v["precision"])} | {pct(v["recall"])} | {v["fp"]} | {v["fn"]} |')
    lines.extend(['',f'Majority-class baseline accuracy: **{pct(baseline["accuracy"])}**. This baseline does not rank risk; accuracy alone is not sufficient.','', '## Decision support','', 'A lower threshold usually identifies more potential misses but raises analyst review workload. Select a threshold with operations using the costs of incorrectly escalating versus overlooking a late shipment, rather than optimizing one score in isolation.','', 'The synthetic label includes controlled signal and independent noise. We learn only from pre-outcome fields and evaluate against unseen rows. This experiment is a methodology demonstration, not causal inference or a measured operational improvement.','','## Prioritised example shipments','','| ID | Region | Score | Observed outcome | Leading contributions | Suggested human follow-up |','|---|---|---:|---|---|---|'])
    for r in records[:8]:lines.append(f'| {r["shipment_id"]} | {r["region"]} | {float(r["predicted_risk"]):.1%} | {"Late" if r["actual_late"] else "On time"} | {r["signals"]} | {r["suggested_human_follow_up"]} |')
    lines.extend(['','Explore [the scored hold-out dataset](scored_holdout.csv), [the operational SQL KPI output](operational_kpis.csv) and [machine-readable metrics](metrics.json).','','Generated from `src/report.py`; rerun on input or model changes. No manual result edits.'])
    (out/'evaluation.md').write_text('\n'.join(lines)+'\n')
    return result_obj

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=ROOT/'reports');p.add_argument('--seed',type=int,default=7312026);p.add_argument('--records',type=int,default=480);a=p.parse_args();generate_report(a.out,a.seed,a.records)
    print(f'Generated evaluation: {a.out}')
