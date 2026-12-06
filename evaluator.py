"""Evidence-based evaluation of software and creative work; standard library only."""
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def evaluate(policy, report):
    domain = report['domain']
    rules = {r['id']: dict(r) for r in policy['domains'][domain]}
    # Explicit user requirements override preferences, not evidence requirements.
    for override in report.get('overrides', []):
        key = override['id']
        if not override.get('instruction', '').strip():
            raise ValueError('Overrides need the actual user instruction')
        if key not in rules:
            rules[key] = {'id': key, 'weight': 1, 'required': True}
        rules[key]['criterion'] = override['instruction']
        rules[key]['required'] = True
    observations = report.get('observations', {})
    rows = []
    for key, rule in rules.items():
        observation = observations.get(key, {})
        status = observation.get('status', 'NOT RUN')
        evidence = observation.get('evidence', '').strip()
        if status not in ('PASS', 'FAIL', 'NOT RUN'):
            raise ValueError(f'Invalid status for {key}')
        if status != 'NOT RUN' and not evidence:
            status = 'NOT RUN'
        score = observation.get('score') if status != 'NOT RUN' else None
        if score is not None and (isinstance(score, bool) or not isinstance(score, (int, float)) or not 0 <= score <= 5):
            raise ValueError(f'Invalid score for {key}: use 0–5')
        rows.append({**rule, 'status': status, 'evidence': evidence, 'score': score})
    failed = any(r['required'] and r['status'] == 'FAIL' for r in rows)
    missing = any(r['required'] and r['status'] == 'NOT RUN' for r in rows)
    scored = [r for r in rows if r['score'] is not None]
    total = sum(r['weight'] for r in rows)
    measured = sum(r['weight'] for r in scored)
    return {'domain': domain, 'decision': 'FAIL' if failed else 'INCOMPLETE' if missing else 'PASS',
            'weighted_score_out_of_100': round(sum(r['score'] / 5 * r['weight'] for r in scored) / measured * 100, 1) if measured else None,
            'score_coverage': round(measured / total, 3) if total else None, 'checks': rows}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('report', type=Path)
    parser.add_argument('--policy', type=Path, default=ROOT / 'policy.json')
    args = parser.parse_args()
    result = evaluate(json.loads(args.policy.read_text()), json.loads(args.report.read_text()))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return {'PASS':0, 'FAIL':1, 'INCOMPLETE':2}[result['decision']]

if __name__ == '__main__': sys.exit(main())
