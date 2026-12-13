"""Build MASTER-SHORTLIST.xlsx / .md from every delivered list plus overnight run files.

Run: python3 -I sourcing/build_master.py   (from repo root)
Overnight run files: sourcing/runs/<varick|clarion>-YYYYMMDD-HHMM.csv using COLS below.
A file sourcing/removed.csv (role,linkedin,reason) drops people found to fail on re-check.
"""
import csv, glob, os, datetime
import openpyxl
from openpyxl.styles import Font, PatternFill

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ['role', 'tier', 'name', 'linkedin', 'location', 'current_title', 'current_company',
        'months_in_current', 'total_ft_years', 'school', 'comp_fit', 'move_likelihood',
        'why', 'risks', 'batch', 'added', 'new_overnight']
TIER_ORDER = {'S': 0, 'A': 1, 'B': 2, 'C': 3}


def h(u):
    return u.lower().strip().rstrip('/').split('/in/')[-1]


def load():
    removed = {}
    rp = os.path.join(ROOT, 'sourcing', 'removed.csv')
    if os.path.exists(rp):
        for r in csv.DictReader(open(rp)):
            removed[(r['role'], h(r['linkedin']))] = r['reason']
    files = [(f, False) for f in sorted(glob.glob(os.path.join(ROOT, '*.csv')))]
    files += [(f, True) for f in sorted(glob.glob(os.path.join(ROOT, 'sourcing', 'runs', '*.csv')))]
    out, seen = [], set()
    for f, overnight in files:
        base = os.path.basename(f)
        role = 'Varick' if base.startswith('varick') else 'Clarion' if base.startswith('clarion') else 'United Accountants' if base.startswith('ua') else 'Temper' if base.startswith('temper') else None
        if not role:
            continue
        for r in csv.DictReader(open(f)):
            key = (role.lower(), h(r.get('linkedin', '')))
            if not key[1] or key in seen or key in removed:
                continue
            if r.get('list', '').lower().startswith('cut'):
                continue
            seen.add(key)
            out.append({
                'role': role, 'tier': r.get('tier', ''), 'name': r.get('name', ''),
                'linkedin': r.get('linkedin', ''), 'location': r.get('location', ''),
                'current_title': r.get('current_title', ''), 'current_company': r.get('current_company', ''),
                'months_in_current': r.get('months_in_current', ''), 'total_ft_years': r.get('total_ft_years', ''),
                'school': r.get('school', ''), 'comp_fit': r.get('comp_fit', ''),
                'move_likelihood': r.get('move_likelihood', ''),
                'why': r.get('why') or r.get('why_varick') or r.get('why_clarion') or '',
                'risks': r.get('risks', ''), 'batch': base.rsplit('.', 1)[0],
                'added': r.get('added', '') or ('overnight' if overnight else 'Dec 9-10'),
                'new_overnight': 'NEW' if overnight else '',
            })
    out.sort(key=lambda r: (r['role'], r['new_overnight'] != 'NEW', TIER_ORDER.get(r['tier'], 9)))
    return out, removed


def main():
    rows, removed = load()
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    new_fill = PatternFill('solid', fgColor='FFF2CC')
    for sheet, filt in [('Overnight NEW', lambda r: r['new_overnight']),
                        ('Varick (all)', lambda r: r['role'] == 'Varick'),
                        ('Temper (all)', lambda r: r['role'] == 'Temper'),
                        ('Clarion (all)', lambda r: r['role'] == 'Clarion'),
                        ('United Accountants (all)', lambda r: r['role'] == 'United Accountants')]:
        ws = wb.create_sheet(sheet)
        ws.append(COLS)
        for c in ws[1]:
            c.font = Font(bold=True)
        for r in filter(filt, rows):
            ws.append([r[k] for k in COLS])
            if r['new_overnight']:
                for c in ws[ws.max_row]:
                    c.fill = new_fill
        ws.freeze_panes = 'D2'
        for col, w in zip('ABCDEFGHIJKLMNOPQ', [8, 5, 24, 40, 20, 34, 24, 7, 7, 26, 6, 6, 60, 60, 28, 16, 6]):
            ws.column_dimensions[col].width = w
    log = wb.create_sheet('Run log')
    log.append(['entry'])
    lp = os.path.join(ROOT, 'sourcing', 'RUN-LOG.md')
    if os.path.exists(lp):
        for line in open(lp).read().splitlines():
            log.append([line])
    if removed:
        rm = wb.create_sheet('Removed on re-check')
        rm.append(['role', 'linkedin', 'reason'])
        for (role, k), why in removed.items():
            rm.append([role, k, why])
    wb.save(os.path.join(ROOT, 'MASTER-SHORTLIST.xlsx'))

    now = datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')
    count = lambda role, new=None: sum(1 for r in rows if r['role'] == role and (new is None or bool(r['new_overnight']) == new))
    md = [f'# Master shortlist: Varick Senior FDE (SF), Temper FDE (SF), plus paused Clarion FDE and United Accountants (NYC)', '',
          f'Last rebuilt {now}. Nothing has been sent to anyone or written to Paraform.', '',
          f'- Varick: {count("Varick")} total, {count("Varick", True)} new overnight',
          f'- Temper: {count("Temper")} total, {count("Temper", True)} new overnight',
          f'- Clarion (paused): {count("Clarion")} total, {count("Clarion", True)} new overnight',
          f'- United Accountants: {count("United Accountants")} total, {count("United Accountants", True)} new overnight',
          f'- Removed on re-check: {len(removed)}', '']
    for role in ('Varick', 'Temper', 'Clarion', 'United Accountants'):
        md += [f'## {role}: new overnight', '', '| Tier | Name | Current | Mo | Yrs | School | Main risk |', '|---|---|---|---|---|---|---|']
        for r in rows:
            if r['role'] == role and r['new_overnight']:
                risk = r['risks'].split('.')[0][:90].replace('|', '/')
                md.append(f"| {r['tier']} | [{r['name']}]({r['linkedin']}) | {r['current_title'][:40]} @ {r['current_company'][:24]} | {r['months_in_current']} | {r['total_ft_years']} | {r['school'][:28]} | {risk} |")
        md.append('')
    md += ['Earlier lists (already delivered) are in the Varick (all) and Clarion (all) tabs of MASTER-SHORTLIST.xlsx.', '']
    if os.path.exists(lp):
        md += ['## Run log', '', open(lp).read()]
    open(os.path.join(ROOT, 'MASTER-SHORTLIST.md'), 'w').write('\n'.join(md) + '\n')
    print('rows', len(rows), 'varick', count('Varick'), 'temper', count('Temper'), 'clarion', count('Clarion'), 'ua', count('United Accountants'), 'new', sum(1 for r in rows if r['new_overnight']))


if __name__ == '__main__':
    main()
