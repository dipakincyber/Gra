#!/usr/bin/env python3
"""
Gra Language Interpreter — by Dipak
"""

import sys, re

SYMBOL_TO_NUM = {
    '○': 0, 'zegra': 0,
    '|': 1, 'ekgra': 1,
    '∥': 2, 'dugra': 2,
    '≡': 3, 'tigra': 3,
    '□': 4, 'phigra': 4,
    '△': 5, 'phagra': 5,
    '△|': 6, 'ekphas': 6,
    '△∥': 7, 'duphas': 7,
    '△≡': 8, 'tiphas': 8,
    '△□': 9, 'phiphas': 9,
    '★': 10, 'ekzeg': 10,
}

def parse_number(token):
    t = token.strip()
    if t in SYMBOL_TO_NUM: return SYMBOL_TO_NUM[t]
    try: return int(t)
    except ValueError: pass
    try: return float(t)
    except ValueError: pass
    return None

def tokenize(source):
    return [l for l in source.splitlines() if l.strip() and not l.strip().startswith('#')]

def get_indent(line):
    return len(line) - len(line.lstrip(' '))

def parse_line(line):
    stripped = line.strip()
    if ',' in stripped:
        kw, _, ct = stripped.partition(',')
        return get_indent(line), kw.strip(), ct.strip()
    return get_indent(line), stripped, ''

class GraError(Exception): pass

class Interpreter:
    def __init__(self):
        self.vars = {}

    def resolve(self, token):
        t = token.strip()
        if t.startswith('|-'): return t[2:].strip()
        if t in self.vars: return self.vars[t]
        n = parse_number(t)
        return n if n is not None else t

    def coerce(self, v):
        if isinstance(v, (int, float)): return v
        try: return int(v)
        except: pass
        try: return float(v)
        except: pass
        return v

    def eval_expr(self, expr):
        expr = expr.strip()
        if expr.startswith('|-'): return expr[2:].strip()
        for op in ['>=', '<=', '!=', '>', '<']:
            if op in expr:
                l, r = expr.split(op, 1)
                lv, rv = self.coerce(self.resolve(l)), self.coerce(self.resolve(r))
                return {'>=': lv>=rv, '<=': lv<=rv, '!=': lv!=rv, '>': lv>rv, '<': lv<rv}[op]
        if '=' in expr:
            l, _, r = expr.partition('=')
            lv, rv = self.resolve(l.strip()), self.resolve(r.strip())
            try: return self.coerce(lv) == self.coerce(rv)
            except: return str(lv) == str(rv)
        for op in ['+', '-', '*', '/']:
            if op in expr:
                l, _, r = expr.partition(op)
                lv, rv = self.coerce(self.resolve(l)), self.coerce(self.resolve(r))
                try:
                    res = {'+': lv+rv, '-': lv-rv, '*': lv*rv, '/': lv/rv}[op]
                    return int(res) if isinstance(res, float) and res == int(res) else res
                except: pass
        return self.resolve(expr)

    def interpolate(self, text):
        """Replace variable names in text using word-boundary matching."""
        if text.startswith('|-'): return text[2:].strip()
        # Sort by length descending to replace longer names first
        for k in sorted(self.vars, key=len, reverse=True):
            v = self.vars[k]
            val_str = str(int(v)) if isinstance(v, float) and v == int(v) else str(v)
            # Only replace whole-word occurrences
            text = re.sub(r'\b' + re.escape(k) + r'\b', val_str, text)
        return text

    def dedent(self, lines):
        if not lines: return lines
        m = min(get_indent(l) for l in lines if l.strip())
        return [l[m:] for l in lines]

    def collect_body(self, lines, i, base_indent):
        body = []
        while i < len(lines) and get_indent(lines[i]) > base_indent:
            body.append(lines[i])
            i += 1
        return body, i

    def run(self, lines):
        i = 0
        while i < len(lines):
            line = lines[i]
            indent, kw, ct = parse_line(line)
            stripped = line.strip()

            # Declaration
            if kw in ('int', 'str', 'float'):
                for n in ct.strip('()').split(','):
                    n = n.strip()
                    if n and n not in self.vars:
                        self.vars[n] = 0 if kw == 'int' else (0.0 if kw == 'float' else '')
                i += 1; continue

            # Assignment
            if '=' in stripped and kw not in ('if', 'else if', 'else'):
                vn, _, ve = stripped.partition('=')
                vn = vn.strip()
                if re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', vn):
                    self.vars[vn] = self.eval_expr(ve.strip())
                    i += 1; continue

            # Print
            if kw == 'print':
                print(self.interpolate(ct))
                i += 1; continue

            # End
            if kw == 'end':
                i += 1; continue

            # If block
            if kw == 'if':
                branches = []
                cur_cond = ct
                i += 1
                while True:
                    body, i = self.collect_body(lines, i, indent)
                    branches.append((cur_cond, body))
                    if i < len(lines):
                        ni, nkw, nct = parse_line(lines[i])
                        if ni == indent and nkw == 'else if':
                            cur_cond = nct; i += 1; continue
                        elif ni == indent and nkw == 'else':
                            cur_cond = None; i += 1; continue
                        elif ni == indent and nkw == 'end':
                            i += 1
                    break
                done = False
                for (cond, body) in branches:
                    if done: break
                    if cond is None:
                        self.run(self.dedent(body)); done = True
                    elif self.eval_expr(cond):
                        self.run(self.dedent(body)); done = True
                continue

            # Repeat
            if kw == 'repeat':
                count = self.eval_expr(ct)
                try: count = int(count)
                except: raise GraError(f"repeat needs a number, got: {ct}")
                i += 1
                body, i = self.collect_body(lines, i, indent)
                if i < len(lines) and parse_line(lines[i])[1] == 'end':
                    i += 1
                for _ in range(count):
                    self.run(self.dedent(body))
                continue

            i += 1

def run_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        source = f.read()
    Interpreter().run(tokenize(source))

def run_repl():
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("  Gra Language  —  by Dipak")
    print("  type 'exit,' to quit")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
    interp = Interpreter()
    buf, depth = [], 0
    while True:
        try:
            line = input("... " if depth > 0 else "gra> ")
        except (EOFError, KeyboardInterrupt):
            print("\nbye!"); break
        if line.strip() == 'exit,':
            print("bye!"); break
        buf.append(line)
        s = line.strip()
        if any(s.startswith(k+',') for k in ('if','else if','else','repeat')): depth += 1
        elif s.startswith('end,'): depth = max(0, depth-1)
        if depth == 0 and buf:
            try: interp.run(tokenize('\n'.join(buf)))
            except GraError as e: print(f"[error] {e}")
            buf = []

if __name__ == '__main__':
    if len(sys.argv) > 1: run_file(sys.argv[1])
    else: run_repl()
