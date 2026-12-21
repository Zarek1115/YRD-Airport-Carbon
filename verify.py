"""Recalculate the data tables and verify their SHA-256 checksums. Python 3.9+."""
import csv
import hashlib
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal as D
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'


def rows(name):
    with (DATA / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f)


def require(ok, detail):
    if not ok:
        raise ValueError(f'Check failed: {detail}')


def verify():
    hashes = (ROOT / 'SHA256SUMS').read_text(encoding='utf8').splitlines()
    for line in hashes:
        digest, filename = line.split('  ', 1)
        require(hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() == digest, filename)
    params = list(rows('aircraft_parameters'))
    fuel = {r['aircraft_type']: D(r['fuel_kg_per_lto']) for r in params}
    require(len(params) == len(fuel) == 31, 'types')
    require(all(D(r['co2_kg_per_kg_fuel']) == D('3.16') for r in params), 'factor')
    airports = [r['iata'] for r in rows('airports')]
    require(len(set(airports)) == len(airports) == 24, 'airport codes')
    days = [(date(2019, 1, 1) + timedelta(days=i)).isoformat() for i in range(1826)]
    totals = {day: Counter() for day in days}
    seen = set()
    tables = [rows('daily_' + name) for name in ('aircraft', 'operations', 'emissions', 'top10')]
    for ac, ops, em, top in zip_longest(*tables):
        require(all((ac, ops, em, top)), 'table length')
        key = (ac['iata'], ac['date'])
        require(key not in seen and key[0] in airports and key[1] in totals, key)
        seen.add(key)
        require(all((r['iata'], r['date']) == key for r in (ac, ops, em, top)), key)
        code, day = key
        departures = sum(int(ac[k]) for k in fuel)
        kg = sum(int(ac[k]) * rate for k, rate in fuel.items())
        co2 = kg * D('3.16')
        require(departures == int(ops['departures_by_type']), key)
        require(kg == D(em['lto_fuel_kg']) and co2 == D(em['lto_co2_kg']), key)
        require(co2 / 1000 == D(em['lto_co2_t']), key)
        actual = int(ops['actual_movements'])
        plan = int(ops['scheduled_movements'])
        require(plan > 0 and 0 <= departures <= actual and bool(actual) == bool(departures), key)
        require(abs(D(ops['execution_pct']) - D(actual)*100/plan) <= D('0.01'), key)
        require(not ops['release_normal_pct'] or 0 < D(ops['release_normal_pct']) <= 100, key)
        require(code != 'WHA' or day >= '2021-04-30', key)
        require(day not in ('2019-11-10', '2019-12-10'), key)
        for i in range(1, 11):
            point, n = top[f'point_{i}'], top[f'count_{i}']
            require((not point and not n) or (len(point) == 3 and n.isdigit()), key)
        t = totals[day]
        t['airport_count'] += 1
        t['lto_co2_t'] += co2 / 1000
        for field in ('actual_movements', 'scheduled_movements', 'seats', 'departures_by_type'):
            t[field] += int(ops[field])
    require(len(seen) == 42912, 'number of records')
    complete = [d for d, t in totals.items() if t['airport_count'] == (23 if d < '2021-04-30' else 24)]
    require(len(complete) == 1808, 'complete days')
    for day, r in zip_longest(complete, rows('daily_cluster')):
        require(r and r['date'] == day, day)
        for field in r.keys() - {'date'}:
            require(D(r[field]) == totals[day][field], (day, field))
    total = sum(t['lto_co2_t'] for t in totals.values())
    require(total == D('10299305.07107088'), total)
    print('OK | 42,912 airport-days | 1,808 complete cluster days | 31 aircraft types')


if __name__ == '__main__':
    verify()
