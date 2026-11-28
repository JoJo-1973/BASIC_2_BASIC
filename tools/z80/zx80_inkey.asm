; INKEY emulation for the ZX80 4K ROM: one scan of the keyboard, no waiting.
; Called with USR(n): the ZX80 enters the routine with HL = n and takes the result from HL.
; Returns: HL = code of the key as in the ROM key table (L mode code, SHIFT plane if SHIFT is held),
;          $FFFF (-1) = no key, $FFFE (-2) = more than one key.
        .ORG    $402B
START:  LD      HL,$FFFF        ; H collects the column, L the row
        LD      B,$FE
        LD      C,B
        IN      A,(C)           ; first half-row (SHIFT,Z,X,C,V)
        OR      $01             ; ignore SHIFT in the column mask
EACH:   OR      $E0
        LD      D,A
        CPL
        CP      $01
        SBC     A,A             ; $FF if no key in this half-row, else 0
        OR      B
        AND     L
        LD      L,A             ; row mask (stays $FF if no key)
        LD      A,H
        AND     D
        LD      H,A             ; column mask
        RLC     B               ; next half-row
        IN      A,(C)
        JR      C,EACH
        RRA                     ; carry = 0 if SHIFT is pressed
        RL      H
        LD      B,H
        LD      C,L
        LD      A,C
        INC     A
        JR      Z,NOKEY         ; row mask $FF: no key
        SRA     B               ; the decoding of the ROM (KEY-LINE)
        SBC     A,A
        OR      $26
        LD      L,$05
        SUB     L
KEYLN:  ADD     A,L
        SCF
        RR      C
        JR      C,KEYLN
        INC     C
        JR      NZ,MULTI
        LD      C,B
        DEC     L
        LD      L,$01
        JR      NZ,KEYLN
        LD      E,A
        LD      D,$00
        LD      HL,$006B        ; MAIN-KEYS - 1
        ADD     HL,DE
        LD      L,(HL)
        LD      H,$00
        RET
MULTI:  LD      HL,$FFFE
        RET
NOKEY:  LD      HL,$FFFF
        RET
