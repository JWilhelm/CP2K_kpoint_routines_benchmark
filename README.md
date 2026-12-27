# General k-point routines in CP2K: test of the cleanup

Inputs and outputs for a CP2K pull request that replaces several copies of general k-point code by one routine each. No result may change.

- `aln_wannier90_6x6x4/`: AlN crystal, 6x6x4 k-points, export to Wannier90 (input `aln.inp`), 2 MPI ranks with one thread each. Six runs with the current CP2K master of 27 December 2026 (commit 19fea699d5) and six with the pull request, in turn on the same machine.

| | current CP2K master | pull request |
|---|---|---|
| Mean run time | 10.6 s | 10.6 s |
| Fastest and slowest run | 10.0 s, 11.8 s | 9.9 s, 11.6 s |
| Memory per rank | 268 to 270 MiB | 268 to 271 MiB |

- `regtests/`: CP2K regression tests of 41 affected test directories with one MPI rank and one thread, twice with the current CP2K master and once with the pull request. 864 of 864 checks are correct in all three runs. The directory `QS/regtest-gw-kpoints` was not run, because this build has no GreenX library.
- `compare_outputs.py`: compares all 8693 output files of these runs; `regtests/compare_outputs.txt` is its result. 8129 files are identical byte by byte. In the text files, everything agrees except dates, folder names, run times, memory, and in 18 files the number of atoms that are treated at once, which CP2K chooses from the free memory (it also changes between the two runs of the current CP2K master). The five TREXIO files differ in time stamps only; `h5diff` finds no difference in their data.
- `regtests/compare_outputs_export_folders.txt`: the comparison above was made with the first commit of the pull request. After the second commit, which moves the orbitals on the full mesh into `kpoint_full_mesh_orbitals.F`, all 864 checks were run again (`regtests/this_pull_request.log`), and all 7691 output files of the eight test directories with exports and k-point moments (topology, wannier90-projections, casino, trexio, trexio-2, kp-6, kp-1-spglib, moments-kpoints) were compared with the current CP2K master again. No result differs. The run times in the table above are from this final version.
