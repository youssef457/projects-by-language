# Dames (N-Queens) in C

An interactive console game. You choose a size N, the program creates an N x N board and goes through it cell by cell. On every free cell you decide whether to place a dame (queen).

## Rules
Two dames may not share a row, a column or a diagonal.

## Board symbols
| Symbol | Meaning |
|---|---|
| `D` | a dame |
| `B` | banned (attacked by a dame) |
| `.` | free |

## Build and run
Needs a C compiler with C99 support (variable length arrays).

```bash
gcc -std=c99 -Wall -Wextra dames.c -o dames
./dames
```

## How to play
1. Enter the board size (a positive number).
2. For each free cell `(row,column)`, starting at 0, type `Y` (capital) to place a dame. Any other letter skips the cell.
3. The final board is printed at the end.

Example for N = 4: place dames at (0,1), (1,3), (2,0) and (3,2).

## Functions
| Function | Task |
|---|---|
| `verfCol` | checks that the column has no dame |
| `verfRow` | checks that the row has no dame |
| `verfDeg1` | checks the diagonal from top left to bottom right |
| `verfDeg` | checks the diagonal from top right to bottom left |
| `fillMat` | places a dame and marks the banned cells |
| `printResult` | prints the board |

## Limitations
- Cells are visited once, so a choice cannot be undone.
- The program does not solve the puzzle itself, so you may end with fewer than N dames.
- Very large N can overflow the stack.
