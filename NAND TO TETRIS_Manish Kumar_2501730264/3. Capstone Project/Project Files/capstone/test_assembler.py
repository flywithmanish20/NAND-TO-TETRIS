"""Own sanity tests for assembler.py. Run:  python test_assembler.py
These do NOT replace comparing against the official .hack files."""
import unittest
from assembler import assemble

ADD_ASM = """// Add.asm
@2
D=A
@3
D=D+A
@0
M=D
"""
ADD_HACK = ["0000000000000010", "1110110000010000", "0000000000000011",
            "1110000010010000", "0000000000000000", "1110001100001000"]


class T(unittest.TestCase):
    def test_add(self):
        code, errs = assemble(ADD_ASM)
        self.assertEqual(errs, [])
        self.assertEqual(code, ADD_HACK)

    def test_labels_and_vars(self):
        code, errs = assemble("@i\nM=1\n(L)\n@L\n0;JMP\n@j\n")
        self.assertEqual(errs, [])
        self.assertEqual(code[0], format(16, "016b"))   # i
        self.assertEqual(code[2], format(2, "016b"))    # L at instr 2
        self.assertEqual(code[4], format(17, "016b"))   # j

    def test_error_line_number(self):
        code, errs = assemble("// c\n\n@1\nD=Q+1\n")
        self.assertEqual(len(errs), 1)
        self.assertTrue(errs[0].startswith("Line 4:"))

    def test_predefined(self):
        code, errs = assemble("@SCREEN\n@KBD\n@R5\n")
        self.assertEqual(code, [format(16384, "016b"), format(24576, "016b"), format(5, "016b")])


if __name__ == "__main__":
    unittest.main()
