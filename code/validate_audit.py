#!/usr/bin/env python3
"""Validate recovered review CSVs; never substitute for source verification.

Usage:
  python validate_audit.py --data-dir recovered_csvs --out audit_validation.json

Required inputs: application_coding.csv, contextual_bibliography.csv,
application_bibliography.csv, source_evidence.csv. Field definitions are in
adjacent audit_schemas.json. Unknown codes are preserved, not treated as negatives.
Differences from submitted counts are reported, not forced to match.
"""
from __future__ import annotations
import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

ALLOWED = {'1', '0', 'unreported', 'unclear', 'not_applicable'}
CODE_FIELDS = [
    'any_separation', 'shift_demonstrated', 'foundation_finetuning', 'uq_any',
    'uq_calibrated_probabilities', 'uq_ensemble', 'uq_prediction_interval',
    'uq_input_product', 'uq_reference_label', 'uq_scenario', 'explainability',
    'code_available', 'headline_random', 'headline_spatial_block', 'headline_time',
    'headline_event', 'headline_region', 'headline_sensor',
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, default=Path('audit_validation.json'))
    args = parser.parse_args()
    errors: list[str] = []
    warnings: list[str] = []
    root = Path(__file__).resolve().parent
    schema = json.loads((root / 'audit_schemas.json').read_text(encoding='utf-8'))
    reference = json.loads((root / 'submitted_aggregate_reference.json').read_text(encoding='utf-8'))

    def read(name: str) -> list[dict[str, str]]:
        path = args.data_dir / name
        if not path.is_file():
            errors.append(f'Missing required file: {name}')
            return []
        try:
            with path.open(encoding='utf-8-sig', newline='') as stream:
                reader = csv.DictReader(stream)
                missing = sorted(set(schema[name]) - set(reader.fieldnames or []))
                if missing:
                    errors.append(f'{name}: missing fields {missing}')
                rows = [{str(k): (v or '').strip() for k, v in r.items() if k is not None}
                        for r in reader]
            if not rows:
                errors.append(f'{name}: no data rows; an empty template is not evidence')
            return rows
        except (OSError, UnicodeError, csv.Error) as exc:
            errors.append(f'{name}: {exc}')
            return []

    apps = read('application_coding.csv')
    app_bib = read('application_bibliography.csv')
    context = read('contextual_bibliography.csv')
    evidence = read('source_evidence.csv')

    def id_check(rows: list[dict[str, str]], name: str) -> set[str]:
        ids = [row.get('study_id', '') for row in rows]
        if any(not x for x in ids):
            errors.append(f'{name}: blank study_id')
        duplicates = sorted(k for k, v in Counter(ids).items() if k and v > 1)
        if duplicates:
            errors.append(f'{name}: duplicate study_id values {duplicates}')
        return set(ids) - {''}

    ids = id_check(apps, 'application_coding.csv')
    bib_ids = id_check(app_bib, 'application_bibliography.csv')
    context_ids = id_check(context, 'contextual_bibliography.csv')
    if ids != bib_ids:
        errors.append(f'Application bibliography/coding mismatch: '
                      f'coding-only={sorted(ids-bib_ids)}, bibliography-only={sorted(bib_ids-ids)}')
    if ids & context_ids:
        warnings.append('Some IDs occur in both corpora. Document legitimate overlap; '
                        'never merge denominators or count context as application evidence.')
    canonical = [r.get('canonical_study_id', '') for r in app_bib]
    for key, n in Counter(canonical).items():
        if key and n > 1:
            warnings.append(f'Canonical study {key} has {n} retained reports; '
                            'check preprint/journal dependence and counting unit.')

    valid_evidence: set[tuple[str, str, str]] = set()
    for row in evidence:
        sid, field, value = (row.get(k, '') for k in ('study_id', 'field', 'coded_value'))
        if sid not in ids:
            errors.append(f'Source evidence references unknown application ID: {sid!r}')
        locator = any(row.get(k, '') for k in ('printed_page', 'pdf_page_index', 'section_or_table'))
        if not (row.get('source_identifier') and locator and row.get('evidence_paraphrase')):
            errors.append(f'{sid}/{field}: source identifier, locator and evidence paraphrase required')
        else:
            valid_evidence.add((sid, field, value))
        if not row.get('verified_by') or not row.get('verified_date'):
            warnings.append(f'{sid}/{field}: evidence verification identity/date missing')

    for row in apps:
        sid = row.get('study_id', '(blank)')
        for field in CODE_FIELDS:
            if row.get(field, '') not in ALLOWED:
                errors.append(f'{sid}/{field}: invalid or blank code {row.get(field, "")!r}; '
                              'use an explicit unknown code where appropriate')
        for field in ('headline_event', 'headline_time', 'headline_region', 'headline_sensor'):
            if row.get(field) == '1' and row.get('any_separation') != '1':
                errors.append(f'{sid}: positive {field} requires any_separation=1')
        for field in ('uq_calibrated_probabilities', 'uq_ensemble', 'uq_prediction_interval',
                      'uq_input_product', 'uq_reference_label', 'uq_scenario'):
            if row.get(field) == '1' and row.get('uq_any') != '1':
                errors.append(f'{sid}: positive {field} requires uq_any=1')
        for field in ('any_separation', 'foundation_finetuning',
                      'uq_calibrated_probabilities', 'headline_sensor'):
            if row.get(field) == '1' and (sid, field, '1') not in valid_evidence:
                errors.append(f'{sid}/{field}: consequential positive code lacks source-located evidence')
        if any(row.get(f) == '1' for f in CODE_FIELDS if f.startswith('headline_')):
            if not row.get('principal_evaluation_locator') or not row.get('principal_selection_rule'):
                errors.append(f'{sid}: headline coding needs principal-evaluation locator and selection rule')
        countries = [c for c in row.get('country_codes', '').split('|') if c]
        if len(countries) != len(set(countries)):
            errors.append(f'{sid}: duplicate territory within one study')
        if any(not re.fullmatch(r'[A-Z]{3}', c) for c in countries):
            errors.append(f'{sid}: malformed ISO3 territory code (syntax check only)')
        if not row.get('coder') or not row.get('coding_date') or not row.get('codebook_version'):
            warnings.append(f'{sid}: coder/date/codebook provenance incomplete')

    # Every denominator remains the actual number of input study records.
    n = len(apps)
    counts = {f: sum(r.get(f) == '1' for r in apps) for f in CODE_FIELDS}
    unknown = {f: dict(Counter(r.get(f, '') for r in apps if r.get(f) not in {'0', '1'}))
               for f in CODE_FIELDS}
    hazards = Counter()
    countries = Counter()
    for row in apps:
        hazards.update(set(filter(None, row.get('hazards', '').split('|'))))
        countries.update(set(filter(None, row.get('country_codes', '').split('|'))))
    assignable = sum(bool(row.get('country_codes')) for row in apps)
    groups = {}
    for label, code in [('foundation', '1'), ('other_confirmed', '0')]:
        members = [r for r in apps if r.get('foundation_finetuning') == code]
        groups[label] = {
            'n': len(members),
            'holdouts': {f: sum(r.get('headline_' + f) == '1' for r in members)
                         for f in ('event', 'time', 'region', 'sensor')},
        }
    unclassified = sum(r.get('foundation_finetuning') not in {'0', '1'} for r in apps)
    if unclassified:
        warnings.append(f'{unclassified} studies have unknown/not-applicable fine-tuning codes; '
                        'they were NOT silently assigned to the other group.')
    current = {'application_n': n, 'context_n': len(context), **counts,
               'headline': {f.removeprefix('headline_'): v for f, v in counts.items()
                            if f.startswith('headline_')},
               'hazards': dict(sorted(hazards.items())),
               'country_assignable_studies': assignable,
               'country_unassigned_studies': n-assignable,
               'coded_ISO3_territories': len(countries)}
    comparisons = []
    def compare(key: str, actual, old):
        if isinstance(old, dict):
            if isinstance(actual, dict):
                for subkey, val in old.items():
                    if subkey in actual:
                        compare(key + '.' + subkey, actual[subkey], val)
        elif actual != old:
            comparisons.append({'field': key, 'submitted': old, 'recomputed': actual})
    for key, val in current.items():
        if key in reference:
            compare(key, val, reference[key])
    if comparisons:
        warnings.append('Recomputed values differ from the submitted manuscript. '
                        'Investigate, document corrections, and update all dependent outputs; '
                        'do not force data to reproduce old totals.')
    report = {
        'validation_scope': 'Structural/logical checks only; does not certify source accuracy, '
                            'review completeness, coder independence, agreement, or scientific conclusions.',
        'passed_structural_checks': not errors,
        'ready_for_submission': False,
        'errors': errors, 'warnings': warnings,
        'recomputed': current,
        'percent_of_application_records': {f: round(100*v/n, 3) if n else None
                                          for f, v in counts.items()},
        'unknown_code_counts': unknown, 'model_groups': groups,
        'country_mentions': dict(sorted(countries.items())),
        'differences_from_submitted_reference': comparisons,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'{len(errors)} errors; {len(warnings)} warnings. Report: {args.out}')
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(main())
