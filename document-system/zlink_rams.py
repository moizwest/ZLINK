"""Z-Link RAMS module — Risk Assessment (RA) and Method Statement (MS) standard formats.

Approved by the MD on 10 Dec 2026 as the standard for ALL current and upcoming projects.
Modelled on the issued model RA / MS pair and corrected by audit:
  * A4 on the official template (zlink_doc.new_document), no solid fills except the risk-colour cells
  * risk bands stated numerically and every rating computed from the matrix (no hand-typed L/M/H)
  * no residual HIGH allowed
  * MS carries a scope-traceability table: every approved quotation / PO item maps to MS steps and RA rows
  * built-in audit (audit_rams) that must PASS before anything reaches the MD

Usage:  build_ra(spec, out_docx); build_ms(spec, out_docx); report = audit_rams(ra_spec, ms_spec, scope_items)
A project spec holds the project content only. NEVER commit a project spec, client name, PO, price or
contact to this public repository — specs live in the client's Drive folder.
"""
import re
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import zlink_doc as Z

C = WD_ALIGN_PARAGRAPH.CENTER
RISK_COL = {'L': '92D050', 'M': 'FFD966', 'H': 'FF5B5B'}   # functional colour coding (matrix + RR cells only)


def band(rr):
    """LOW 1-4, MEDIUM 5-9, HIGH 10-25 (spec clause R3)."""
    return 'L' if rr <= 4 else ('M' if rr <= 9 else 'H')


# ---------------------------------------------------------------- helpers
def _heading(doc, text):
    p = Z.section_heading(doc, text)
    p.paragraph_format.keep_with_next = True
    return p


def _shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol)
    tcPr.append(s)


def _rowflags(t, header=True):
    for i, row in enumerate(t.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if header and i == 0:
            trPr.append(OxmlElement('w:tblHeader'))


def _bullets(doc, items, size=10, intro=None):
    if intro:
        Z.para(doc, intro, size, after=2).paragraph_format.keep_with_next = True
    for n, it in enumerate(items):
        p = Z.para(doc, '', size, after=1)
        p.paragraph_format.left_indent = Mm(5); p.paragraph_format.first_line_indent = Mm(-4)
        p.paragraph_format.keep_with_next = n < 2
        if isinstance(it, (tuple, list)):
            r = p.add_run('•  ' + it[0] + ' '); r.bold = True; r.font.size = Pt(size)
            r = p.add_run(it[1]); r.font.size = Pt(size)
        else:
            r = p.add_run('•  ' + it); r.font.size = Pt(size)


def _cell_bullets(c, items, size):
    c.text = ''
    for n, line in enumerate(items):
        p = c.paragraphs[0] if n == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run('• ' + line); r.font.size = Pt(size); r.font.name = Z.FONT


def _title(doc, title, sub):
    Z.para(doc, title, 15, True, color=Z.NAVY, align=C, after=1)
    Z.para(doc, sub, 11, True, align=C, after=6)


def _signatures(doc, approver='APPROVED BY (CLIENT)'):
    Z.para(doc, '', after=2)
    _heading(doc, '11. APPROVAL SIGNATURES')
    s = doc.add_table(rows=5, cols=3); s.style = 'Table Grid'; Z.fix_grid(s, [63.3, 63.3, 63.4])
    cols = [['PREPARED BY', 'Name: Moiz Husain', 'Designation: MD / Technical Sales Engineer', 'Signature & Company Stamp:', 'Date:'],
            ['REVIEWED BY', 'Name: Moiz Husain', 'Designation: Managing Director', 'Signature & Company Stamp:', 'Date:'],
            [approver, 'Name:', 'Designation: Client Representative', 'Signature & Company Stamp:', 'Date:']]
    for j, col in enumerate(cols):
        for i, v in enumerate(col):
            Z.cellset(s.cell(i, j), v, 9.5, bold=(i == 0), color=Z.NAVY if i == 0 else None, align=C if i == 0 else None)
    s.rows[3].height = Mm(24)
    _rowflags(s, header=False)


def _contacts(doc, rows):
    Z.kv_table(doc, rows, [60, 130])


def _out_of_scope(doc, spec):
    if spec.get('out_of_scope'):
        _bullets(doc, spec['out_of_scope'], intro='Outside the approved scope (exclusions of the approved quotation):')


# ---------------------------------------------------------------- RISK ASSESSMENT
def build_ra(spec, out):
    doc = Z.new_document('Risk Assessment ' + spec['ref'])
    _title(doc, 'RISK ASSESSMENT', spec['subtitle'])
    _heading(doc, '1. DOCUMENT INFORMATION')
    Z.kv_table(doc, spec['info'], [48, 142])
    _heading(doc, '2. SCOPE OF WORK')
    for ptxt in spec['scope']:
        Z.para(doc, ptxt, after=3)
    _heading(doc, '3. RISK RATING METHODOLOGY')
    Z.para(doc, 'Risk is assessed as the product of Likelihood (L) and Severity (S), each rated 1 to 5. The Risk Rating (RR = L × S) '
           'is banded as LOW (1–4), MEDIUM (5–9) or HIGH (10–25) per the matrix in Section 4. Each hazard is rated for initial risk '
           '(before controls) and residual risk (after controls); every rating is taken directly from the same matrix. The objective '
           'is to reduce all risks to As Low As Reasonably Practicable (ALARP). No activity may proceed with a residual HIGH rating.', after=2)
    doc.add_paragraph().add_run().add_break(__import__('docx').enum.text.WD_BREAK.PAGE)
    _heading(doc, '4. RISK MATRIX')
    sev = ['1\nNegligible', '2\nMinor', '3\nModerate', '4\nMajor', '5\nCatastrophic']
    lik = ['5 - Almost Certain', '4 - Likely', '3 - Possible', '2 - Unlikely', '1 - Rare']
    t = doc.add_table(rows=6, cols=6); t.style = 'Table Grid'; Z.fix_grid(t, [40, 30, 30, 30, 30, 30])
    Z.cellset(t.cell(0, 0), 'Likelihood / Severity', 9, True, Z.NAVY, C)
    for j, s in enumerate(sev):
        Z.cellset(t.cell(0, j + 1), s, 9, True, Z.NAVY, C)
    for i, l in enumerate(lik):
        L = 5 - i
        Z.cellset(t.cell(i + 1, 0), l, 9, True, align=C)
        for S in range(1, 6):
            rr = L * S; b = band(rr); c = t.cell(i + 1, S)
            Z.cellset(c, f'{b} ({rr})', 9, True, align=C); _shade(c, RISK_COL[b])
    for row in t.rows:
        for c in row.cells: c.vertical_alignment = VA.CENTER
    Z.para(doc, '', after=3)
    k = doc.add_table(rows=2, cols=3); k.style = 'Table Grid'; Z.fix_grid(k, [63.3, 63.3, 63.4])
    for j, (b, title, txt) in enumerate([('L', 'L — LOW (1–4)', 'Acceptable — monitor and continue'),
                                         ('M', 'M — MEDIUM (5–9)', 'Acceptable with controls — reduce to ALARP'),
                                         ('H', 'H — HIGH (10–25)', 'Unacceptable — additional controls required before work proceeds')]):
        Z.cellset(k.cell(0, j), title, 9, True, align=C); _shade(k.cell(0, j), RISK_COL[b])
        Z.cellset(k.cell(1, j), txt, 8.5, align=C)
    Z.para(doc, '', after=4)
    _heading(doc, '5. RISK ASSESSMENT — HAZARDS, CONTROLS AND RESIDUAL RISK')
    H = ['Sr.\nNo.', 'Work Activity / Task', 'Hazard / Risk Description', 'Persons at Risk', 'L', 'S', 'RR',
         'Control Measures / Mitigation', 'L', 'S', 'RR', 'Responsible Person']
    W = [7, 25, 30, 18, 5.5, 5.5, 9, 51, 5.5, 5.5, 9, 19]
    R = spec['hazards']
    t = doc.add_table(rows=1 + len(R), cols=len(H)); t.style = 'Table Grid'; Z.fix_grid(t, W, cell_margin_mm=0.8)
    FS = 7.5
    for j, h in enumerate(H):
        Z.cellset(t.cell(0, j), h, FS, True, Z.NAVY, C)
    for i, h in enumerate(R, 1):
        vals = [str(i), h['activity'], h['hazard'], h['persons'], str(h['L']), str(h['S']), None, None,
                str(h['L2']), str(h['S2']), None, h['resp']]
        for j, v in enumerate(vals):
            if v is not None:
                Z.cellset(t.cell(i, j), v, FS, align=C if j in (0, 4, 5, 8, 9) else None)
        for j, rr in ((6, h['L'] * h['S']), (10, h['L2'] * h['S2'])):
            b = band(rr); Z.cellset(t.cell(i, j), f'{b}\n({rr})', FS, True, align=C); _shade(t.cell(i, j), RISK_COL[b])
        _cell_bullets(t.cell(i, 7), h['controls'], FS)
        for c in t.rows[i].cells:
            c.vertical_alignment = VA.CENTER
    _rowflags(t)
    Z.para(doc, '', after=2)
    _heading(doc, '6. PERSONAL PROTECTIVE EQUIPMENT (PPE) — MANDATORY')
    _bullets(doc, spec['ppe'], intro=spec.get('ppe_intro', 'All Z-Link personnel wear, as a minimum, the following PPE during the works:'))
    _heading(doc, '7. SCOPE EXCLUSIONS — ACTIVITIES NOT PERMITTED UNDER THIS RISK ASSESSMENT')
    _bullets(doc, spec['exclusions'])
    Z.para(doc, spec['exclusions_note'], after=2)
    _out_of_scope(doc, spec)
    _heading(doc, '8. TRAINING AND COMPETENCY REQUIREMENTS')
    _bullets(doc, spec['training'])
    _heading(doc, '9. EMERGENCY PROCEDURES')
    _bullets(doc, spec['emergency'])
    Z.para(doc, '', after=1)
    _contacts(doc, spec['contacts'])
    _heading(doc, '10. MONITORING, REVIEW AND COMMUNICATION')
    _bullets(doc, spec['monitoring'])
    _signatures(doc, spec.get('approver', 'APPROVED BY (CLIENT)'))
    doc.save(out)


# ---------------------------------------------------------------- METHOD STATEMENT
def build_ms(spec, out):
    doc = Z.new_document('Method Statement ' + spec['ref'])
    _title(doc, 'METHOD STATEMENT', spec['subtitle'])
    _heading(doc, '1. DOCUMENT INFORMATION')
    Z.kv_table(doc, spec['info'], [48, 142])
    _heading(doc, '2. PURPOSE AND SCOPE')
    Z.para(doc, spec['purpose'], after=2)
    if spec.get('trace'):
        Z.para(doc, 'Approved scope — every item of the approved quotation(s) and where it is executed:', 10, True,
               after=2).paragraph_format.keep_with_next = True
        t = doc.add_table(rows=1 + len(spec['trace']), cols=4); t.style = 'Table Grid'; Z.fix_grid(t, [16, 116, 30, 28])
        for j, h in enumerate(['Item', 'Approved scope (as quoted and ordered)', 'MS Steps', 'RA Rows']):
            Z.cellset(t.cell(0, j), h, 8.5, True, Z.NAVY, C)
        for i, row in enumerate(spec['trace'], 1):
            for j, v in enumerate(row):
                Z.cellset(t.cell(i, j), v, 8.5, align=C if j != 1 else None)
        _rowflags(t)
        Z.para(doc, '', after=2)
    for ptxt in spec['scope_paras']:
        Z.para(doc, ptxt, after=2)
    _heading(doc, '3. PROJECT TEAM AND RESPONSIBILITIES')
    _bullets(doc, spec['team'])
    if spec.get('team_note'):
        Z.para(doc, spec['team_note'], 9.5, after=2)
    _heading(doc, '4. EQUIPMENT SPECIFICATIONS AND COMPETENCY')
    Z.kv_table(doc, spec['equipment'], [48, 142])
    _heading(doc, '5. MATERIAL SPECIFICATIONS')
    _bullets(doc, spec['materials'])
    _heading(doc, '6. SCOPE EXCLUSIONS — ACTIVITIES NOT PERMITTED UNDER THIS METHOD STATEMENT')
    _bullets(doc, spec['exclusions'])
    Z.para(doc, spec['exclusions_note'], after=2)
    _out_of_scope(doc, spec)
    _heading(doc, '7. SEQUENCE OF WORK — STEP-BY-STEP METHOD')
    Z.para(doc, spec['sequence_intro'], after=3)
    H = ['Step', 'Activity', 'Description / Method', 'PPE / Tools', 'Responsible', 'Hazard Ref.']
    W = [10, 29, 84, 31, 22, 14]
    P = spec['phases']
    nrows = 1 + sum(1 + len(s) for _, s in P)
    t = doc.add_table(rows=nrows, cols=len(H)); t.style = 'Table Grid'; Z.fix_grid(t, W, cell_margin_mm=0.9)
    FS = 8
    for j, h in enumerate(H):
        Z.cellset(t.cell(0, j), h, FS, True, Z.NAVY, C)
    r = 1
    for phase, steps in P:
        m = t.cell(r, 0).merge(t.cell(r, len(H) - 1))
        Z.cellset(m, phase, FS, True, Z.NAVY)
        for p in m.paragraphs: p.paragraph_format.keep_with_next = True
        r += 1
        for (no, act, desc, ppe, resp, ref) in steps:
            Z.cellset(t.cell(r, 0), no, FS, align=C)
            Z.cellset(t.cell(r, 1), act, FS, True)
            _cell_bullets(t.cell(r, 2), desc, FS)
            Z.cellset(t.cell(r, 3), ppe, FS)
            Z.cellset(t.cell(r, 4), resp, FS)
            Z.cellset(t.cell(r, 5), ref, FS, align=C)
            for c in t.rows[r].cells:
                c.vertical_alignment = VA.CENTER
            r += 1
    _rowflags(t)
    Z.para(doc, '', after=2)
    _heading(doc, '8. QUALITY CONTROL HOLD POINTS')
    _bullets(doc, spec['hold_points'], intro='The following hold points require sign-off before work progresses:')
    _heading(doc, '9. EMERGENCY PROCEDURES')
    _bullets(doc, spec['emergency'])
    _contacts(doc, spec['contacts'])
    _heading(doc, '10. ENVIRONMENTAL CONSIDERATIONS')
    _bullets(doc, spec['environment'])
    _signatures(doc, spec.get('approver', 'APPROVED BY (CLIENT)'))
    doc.save(out)


# ---------------------------------------------------------------- AUDIT (clause R/M audit checklist)
PRICE_RX = re.compile(r'\bAED\b|\bprice\b|\brate\s*\(|\bamount\b|\bcost\b|\d{1,3}(,\d{3})+\.\d{2}', re.I)
# MD rule 17 Nov 2026: RA / MS carry no LPO / PO details and no financial wording (advance, payment, invoice, contract value)
COMM_RX = re.compile(r'\bL?PO\s?-?\d{3,}|\bPR\s\d{5,}|purchase order no|\badvance\b|\bpayment\b|\binvoice\b|contract value|goods received', re.I)


def _texts(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values(): yield from _texts(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj: yield from _texts(v)


def audit_rams(ra, ms, scope_items):
    """scope_items: list of (item_no, short description[, [approved terms that must appear in the MS]])
    taken from the APPROVED quotation / PO — quantities, sizes, colours, materials, exclusions.
    Returns (passed: bool, findings: list[str]). Every finding must be fixed before the MD sees the pack."""
    f = []
    # R1 ratings: residual never HIGH; residual never above initial
    for i, h in enumerate(ra['hazards'], 1):
        r1, r2 = h['L'] * h['S'], h['L2'] * h['S2']
        if band(r2) == 'H':
            f.append(f'RA row {i}: residual risk HIGH ({r2}) — add controls')
        if r2 > r1:
            f.append(f'RA row {i}: residual {r2} exceeds initial {r1}')
        if not (1 <= min(h['L'], h['S'], h['L2'], h['S2']) and max(h['L'], h['S'], h['L2'], h['S2']) <= 5):
            f.append(f'RA row {i}: L/S outside 1-5')
    n_ra = len(ra['hazards'])
    # M1 hazard refs in MS exist in RA
    steps = {}
    for _, ss in ms['phases']:
        for (no, act, desc, ppe, resp, ref) in ss:
            steps[no] = act
            for n in re.findall(r'#(\d+)', ref):
                if not 1 <= int(n) <= n_ra:
                    f.append(f'MS step {no}: hazard ref #{n} does not exist in RA (1-{n_ra})')
    # M2 every approved scope item traced to an existing MS step
    trace = {row[0]: row for row in ms.get('trace', [])}
    ms_text = ' '.join(_texts(ms)).lower()
    for si in scope_items:
        item, desc = si[0], si[1]
        for phrase in (si[2] if len(si) > 2 else []):
            if phrase.lower() not in ms_text:
                f.append(f'Scope item {item}: approved term "{phrase}" not found in MS')
        if not item.isdigit():          # register rows such as exclusions / programme: term check only
            continue
        if item not in trace:
            f.append(f'Scope item {item} ({desc}) missing from MS traceability table')
            continue
        for st in re.findall(r'\d+\.\d+', trace[item][2]):
            if st not in steps:
                f.append(f'Scope item {item}: MS step {st} does not exist')
        for n in re.findall(r'\d+', trace[item][3]):
            if not 1 <= int(n) <= n_ra:
                f.append(f'Scope item {item}: RA row {n} does not exist')
    for item in trace:
        if item not in {si[0] for si in scope_items if si[0].isdigit()}:
            f.append(f'MS traceability lists item {item} which is NOT in the approved scope')
    # D1 no prices anywhere
    for name, sp in (('RA', ra), ('MS', ms)):
        for txt in _texts(sp):
            m = PRICE_RX.search(txt) or COMM_RX.search(txt)
            if m:
                f.append(f'{name}: commercial / PO term "{m.group(0)}" in: {txt[:70]}')
    # D2 same references both ways
    if ms['ra_ref'] not in ' '.join(_texts(ms['info'])):
        f.append('MS does not cite its RA reference')
    if ra['ref'] != ms['ra_ref']:
        f.append(f'RA reference {ra["ref"]} differs from the one cited in MS ({ms["ra_ref"]})')
    # D3 duplicate / repeated content inside each document (MD rule 23 Oct + 17 Nov 2026, RAMS 10 Dec 2026):
    # no sentence, bullet or 9-word run may appear twice in the same document. Contacts and signatures are exempt.
    for name, sp in (('RA', ra), ('MS', ms)):
        f += [f'{name}: repeated content "{d}"' for d in find_repeats(sp)]
    return (not f, f)


SHINGLE = 9


def _norm(t):
    return re.sub(r'[^a-z0-9#.\- ]+', ' ', t.lower()).split()


def find_repeats(spec, skip=('contacts', 'approver', 'ref', 'ra_ref', 'subtitle')):
    """Return word runs of SHINGLE words that occur in two different text items of one document."""
    items = []
    for k, v in spec.items():
        if k in skip:
            continue
        if k == 'phases':      # PPE / Responsible / Hazard Ref columns repeat by design
            v = [[st[1], st[2]] for _, ss in v for st in ss]
        if k == 'hazards':     # Persons / Responsible columns repeat by design
            v = [[h['activity'], h['hazard'], h['controls']] for h in v]
        items += [t for t in _texts(v) if len(t.split()) >= SHINGLE]
    seen, reps = {}, []
    for i, t in enumerate(items):
        w = _norm(t)
        for j in range(len(w) - SHINGLE + 1):
            g = ' '.join(w[j:j + SHINGLE])
            if g in seen and seen[g] != i:
                if not any(g in r or r in g for r in reps):
                    reps.append(g)
            seen.setdefault(g, i)
    return reps
