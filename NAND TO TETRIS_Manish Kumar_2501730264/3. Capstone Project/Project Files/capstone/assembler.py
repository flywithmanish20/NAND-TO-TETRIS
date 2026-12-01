#!/usr/bin/env python3
"""Hack assembler (Nand2Tetris Project 06 style) with line-numbered errors.

Usage:  python assembler.py Prog.asm [Prog.hack]
Extra feature (K mod 3 = 1): invalid lines print "Line N: invalid instruction ..."
using the ORIGINAL source line number, instead of crashing.
"""
import re
import sys

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
              "SCREEN": 16384, "KBD": 24576}
PREDEFINED.update({"R%d" % i: i for i in range(16)})

SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


class AsmError(Exception):
    pass


def clean(raw):
    """Remove comments and all whitespace."""
    return re.sub(r"\s+", "", raw.split("//", 1)[0])


def read_lines(text):
    """Return [(original_line_number, cleaned_text)] without blank lines."""
    out = []
    for n, raw in enumerate(text.splitlines(), start=1):
        c = clean(raw)
        if c:
            out.append((n, c))
    return out


def first_pass(lines, errors):
    """Record label addresses; return the list of real instructions."""
    symbols = dict(PREDEFINED)
    instrs = []
    for n, c in lines:
        if c.startswith("("):
            if not (c.endswith(")") and SYMBOL_RE.match(c[1:-1])):
                errors.append("Line %d: invalid instruction '%s' (bad label)" % (n, c))
            elif c[1:-1] in symbols:
                errors.append("Line %d: invalid instruction '%s' (label already defined)" % (n, c))
            else:
                symbols[c[1:-1]] = len(instrs)
        else:
            instrs.append((n, c))
    return symbols, instrs


def encode_c(c):
    dest, jump = "", ""
    if "=" in c:
        dest, c = c.split("=", 1)
    if ";" in c:
        c, jump = c.split(";", 1)
    if c not in COMP or dest not in DEST or jump not in JUMP:
        raise AsmError
    return "111" + COMP[c] + DEST[dest] + JUMP[jump]


def second_pass(instrs, symbols, errors):
    out = []
    next_var = 16
    for n, c in instrs:
        try:
            if c.startswith("@"):
                s = c[1:]
                if s.isdigit():
                    val = int(s)
                    if val > 32767:
                        raise AsmError
                elif SYMBOL_RE.match(s):
                    if s not in symbols:
                        symbols[s] = next_var
                        next_var += 1
                    val = symbols[s]
                else:
                    raise AsmError
                out.append(format(val, "016b"))
            else:
                out.append(encode_c(c))
        except AsmError:
            errors.append("Line %d: invalid instruction '%s'" % (n, c))
    return out


def assemble(text):
    """Return (list_of_16bit_strings, list_of_error_messages)."""
    errors = []
    symbols, instrs = first_pass(read_lines(text), errors)
    code = second_pass(instrs, symbols, errors)
    return code, errors


def main(argv):
    if len(argv) < 2:
        print("Usage: python assembler.py Prog.asm [Prog.hack]")
        return 2
    src = argv[1]
    dst = argv[2] if len(argv) > 2 else re.sub(r"\.asm$", "", src) + ".hack"
    try:
        with open(src) as f:
            text = f.read()
    except OSError as e:
        print("Cannot read file: %s" % e)
        return 2
    code, errors = assemble(text)
    if errors:
        for e in errors:
            print(e)
        print("Assembly failed: %d error(s). No output written." % len(errors))
        return 1
    with open(dst, "w", newline="\n") as f:
        f.write("\n".join(code) + "\n")
    print("Wrote %d instructions to %s" % (len(code), dst))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
