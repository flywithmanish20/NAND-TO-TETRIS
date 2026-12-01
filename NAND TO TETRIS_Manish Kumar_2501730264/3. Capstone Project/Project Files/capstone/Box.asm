// Box.asm  (K = 19)
// While any key is pressed: black box. Key released: box cleared.
// Box: starts at row 19, 20 rows tall, 64 pixels wide = 4 words per row.
// Start address = SCREEN + 32*19 = 16384 + 608 = 16992. Next row = +32 words.

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // key pressed -> black
    @color
    M=0             // no key -> white (clears the box)
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // -1 = 1111111111111111 = 16 black pixels
(DRAW)
    @16992
    D=A
    @addr
    M=D             // addr = first word of the box
    @20
    D=A
    @rows
    M=D             // rows = 20
(ROWLOOP)
    @4
    D=A
    @cols
    M=D             // cols = 4 words per row
(COLLOOP)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = color
    @addr
    M=M+1
    @cols
    M=M-1
    D=M
    @COLLOOP
    D;JGT
    @addr
    D=M
    @28             // 4 words written, so +28 reaches the next row (+32)
    D=D+A
    @addr
    M=D
    @rows
    M=M-1
    D=M
    @ROWLOOP
    D;JGT
    @LOOP
    0;JMP
