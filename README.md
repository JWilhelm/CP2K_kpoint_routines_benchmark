# General k-point routines in CP2K: test of the cleanup

Inputs and outputs for a CP2K pull request that replaces several copies of general k-point code by one routine each. No result may change.

- `aln_wannier90_6x6x4/`: AlN crystal, 6x6x4 k-points, export to Wannier90, 2 MPI ranks with one thread each; six runs with the CP2K master of 27 December 2026 (commit 9db05bb9ed) and six with the pull request, one after the other in turn on the same machine. Input: `aln.inp`.

| | CP2K master | pull request |
|---|---|---|
| Mean run time | 8.1 s | 7.8 s |
| Fastest and slowest run | 7.3 s, 9.6 s | 7.2 s, 8.3 s |
| Memory per rank | 267 to 269 MiB | 266 to 269 MiB |

- `regtests/`: output of the CP2K regression tests of the 42 affected test directories, with one rank and one thread and with two ranks and two threads. 862 of 862 tests are correct in all four runs.
- `compare_outputs.py`: compares all numbers in the text outputs of two regression test runs. With one rank and one thread, all numerical results agree; only times, dates and paths differ.
