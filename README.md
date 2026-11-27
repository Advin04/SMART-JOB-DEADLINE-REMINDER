# Git Conflict Calculator

A small command-line calculator used to practise Git branching, merging and
conflict resolution.

## Run

    python calculator.py 10 / 4
    python calculator.py 6 "*" 7

## Test

    python -m unittest -v

## Git workflow used here

`feature/zero-check` and `feature/rounding` changed the same lines of
`divide()`. The first merged cleanly into `main`. The second conflicted and was
resolved by hand. On GitHub these branches carry the `q1/` prefix.
