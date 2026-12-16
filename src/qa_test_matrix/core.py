"""Pairwise (all-pairs) combinatorial test-case generation."""

from __future__ import annotations

import itertools
import random


def all_pairs(parameters):
    pairs = set()
    keys = sorted(parameters or {})
    for a, b in itertools.combinations(keys, 2):
        for va in parameters[a]:
            for vb in parameters[b]:
                pairs.add((a, va, b, vb))
    return pairs


def _covers(row, pairs):
    covered = set()
    keys = sorted(row)
    for a, b in itertools.combinations(keys, 2):
        covered.add((a, row[a], b, row[b]))
    return covered & pairs


def _complete(partial, parameters, uncovered, rng):
    row = dict(partial)
    keys = sorted(parameters)
    order = keys[:]
    rng.shuffle(order)
    for key in order:
        if key in row:
            continue
        best_value, best_gain = None, -1
        options = list(parameters[key])
        rng.shuffle(options)
        for value in options:
            trial = {**row, key: value}
            gain = len(
                _covers(
                    {**trial, **{k: parameters[k][0] for k in keys if k not in trial}}, uncovered
                )
            )
            if gain > best_gain:
                best_gain, best_value = gain, value
        row[key] = best_value
    return row


def generate_pairwise(parameters, seed=42, max_rows=10000):
    if not parameters:
        return []
    rng = random.Random(seed)
    uncovered = all_pairs(parameters)
    rows = []
    # seed rows from uncovered pairs, completing greedily
    guard = 0
    while uncovered and guard < max_rows:
        guard += 1
        pair = sorted(uncovered, key=lambda p: (str(p[0]), str(p[1]), str(p[2]), str(p[3])))[0]
        a, va, b, vb = pair
        row = _complete({a: va, b: vb}, parameters, uncovered, rng)
        covered = _covers(row, uncovered)
        if not covered:
            break
        uncovered -= covered
        rows.append(row)
    return rows


def verify_coverage(parameters, rows):
    required = all_pairs(parameters)
    covered = set()
    for row in rows or []:
        covered |= _covers(row, required)
    missing = required - covered
    return {
        "ok": not missing,
        "required_pairs": len(required),
        "covered_pairs": len(covered),
        "missing": sorted(missing, key=lambda p: tuple(str(x) for x in p))[:20],
    }
