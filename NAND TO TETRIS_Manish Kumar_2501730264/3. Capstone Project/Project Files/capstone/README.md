# Capstone: Make the Computer Draw a Box (K = 19)
## Setup
1. Install Python 3 and VS Code. Open this folder in VS Code.
2. Put your own lab chips (gates, ALU, Register, PC, RAM16K) into hdl/.
3. Copy official test files and Add/Max/Rect/Pong into official_tests/.
## Commands
    python test_assembler.py
    python assembler.py Box.asm Box.hack
    python assembler.py official_tests/Add.asm out/Add.hack     (then compare with official Add.hack)
Compare with: fc (Windows) or diff (Mac/Linux).
## Hardware tests
Open Hardware Simulator, load CPU.tst / Memory.tst / ComputerAdd.tst etc. Passing message: "End of script - Comparison ended successfully".
## Box
CPU Emulator -> load Box.hack -> Animate: No Animation -> Run; click the screen/keyboard to hold a key.
