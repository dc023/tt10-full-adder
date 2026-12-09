## How it works

The 1-bit full adder is a combinational logic circuit
that adds two binary inputs, A and B, together with
a carry input, Cin.

The circuit produces a sum output and a carry output.

Sum = A XOR B XOR Cin

Cout = (A AND B) OR (Cin AND (A XOR B))

Full adders are fundamental building blocks of
arithmetic logic units and multi-bit binary adders.

## How to test

Apply all eight possible combinations of the inputs
A, B, and Cin. Verify the sum and carry outputs
against the following truth table.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0   | 0   | 0    |
| 0 | 0 | 1   | 1   | 0    |
| 0 | 1 | 0   | 1   | 0    |
| 0 | 1 | 1   | 0   | 1    |
| 1 | 0 | 0   | 1   | 0    |
| 1 | 0 | 1   | 0   | 1    |
| 1 | 1 | 0   | 0   | 1    |
| 1 | 1 | 1   | 1   | 1    |

## External hardware

None.
