# Tiny Maze

Shortest 4-direction S-to-E steps per maze (-1 if unreachable),
stdlib only, deterministic. Rows joined with `#` (stride C+1), one
`#` above and a wall row below, so neighbours p-1/p+1/p-w/p+w need
no bounds check. Frontier-set BFS with a visited set. Short README:
ranking is the whole repo's compressed size. Reads the sole file in
MAKEFUN_INPUT_DIR (/input); writes the matching .out in
MAKEFUN_OUTPUT_DIR (/output). Run: `python3 main.py`.
