"""Compare a normalised transcript with independent, additive audit allocations."""
import json
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path


def units(value):
    value = Decimal(str(value))
    if not value.is_finite() or value < 0:
        raise ValueError('Expected finite non-negative units')
    return value


def reconcile(data):
    earned, allocated, excluded = {}, {}, Counter()
    for row in data['transcript']:
        key = row['key'].strip().upper()
        if not key:
            raise ValueError('Missing credit key')
        status = row['status']
        if status in ('in_progress', 'no_credit', 'planned'):
            excluded[status] += 1
            continue
        if status not in ('passed', 'transfer', 'admission'):
            raise ValueError(f'Unknown credit status for {key}')
        if key in earned:
            raise ValueError(f'Duplicate earned credit for {key}')
        earned[key] = units(row['units'])
        if not earned[key]:
            raise ValueError(f'Check zero-unit credit for {key}')
    for item in data['audit']:
        key = item['key'].strip().upper()
        if not key or key in allocated or not item['parts']:
            raise ValueError(f'Check audit row for {key}')
        allocated[key] = sum(units(v) for v in item['parts'].values())
    differences = sorted(k for k in earned.keys() | allocated.keys()
                         if earned.get(k) != allocated.get(k))
    total = sum(earned.values(), Decimal(0))
    if differences:
        raise ValueError('Missing or unequal credits: ' + ', '.join(differences))
    if total != units(data['audit_total']):
        raise ValueError(f'Transcript total {total} differs from EduRec')
    return dict(credit_records=len(earned), earned_units=str(total),
                by_unit_value=dict(Counter(map(str, earned.values()))),
                excluded=dict(excluded))


if __name__ == '__main__':
    print(json.dumps(reconcile(json.loads(Path(sys.argv[1]).read_text())), indent=2))
