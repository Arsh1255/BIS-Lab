# BIS-Lab

Bio Inspired Systems (23CS5BSBIS), B.M.S. College of Engineering.

- Name: Abdul Khadar D Jamadar
- USN: 1BM24CS005
- Lab incharge: Rachana MS
- HOD: Prof. Kavitha Sooda

[Lab report (PDF)](report/Abdul_Khadar_D_Jamadar_1BM24CS005.pdf)

| Week | Lab date | Experiment | Program | Output |
| --- | --- | --- | --- | --- |
| 1 | 2026-10-03 | Genetic Algorithm for Optimization Problems | [Code](Week_01/genetic_algorithm.py) | [Text](Week_01/output.txt) / [Image](Week_01/output.png) |
| 2 | 2026-10-10 | Particle Swarm Optimization for Function Optimization | [Code](Week_02/particle_swarm.py) | [Text](Week_02/output.txt) / [Image](Week_02/output.png) |
| 3 | 2026-10-24 | Ant Colony Optimization for the Traveling Salesman Problem | [Code](Week_03/ant_colony.py) | [Text](Week_03/output.txt) / [Image](Week_03/output.png) |
| 4 | 2026-10-31 | Cuckoo Search (CS) | [Code](Week_04/cuckoo_search.py) | [Text](Week_04/output.txt) / [Image](Week_04/output.png) |
| 5 | 2026-10-31 | Grey Wolf Optimizer (GWO) | [Code](Week_05/grey_wolf.py) | [Text](Week_05/output.txt) / [Image](Week_05/output.png) |
| 6 | 2026-11-06 | Parallel Cellular Algorithms and Programs | [Code](Week_06/parallel_cellular.py) | [Text](Week_06/output.txt) / [Image](Week_06/output.png) |
| 7 | 2026-11-06 | Optimization via Gene Expression Algorithms | [Code](Week_07/gene_expression.py) | [Text](Week_07/output.txt) / [Image](Week_07/output.png) |

## Running the programs

Python 3.10 or later is sufficient. No third-party packages are required.
Each weekly README gives its run command. All programs use seed 42 and print
the student's USN. Outputs were captured using Python 3.14.4 in Ubuntu under WSL.

The output images are rendered Ubuntu-style terminal transcripts of actual
captured program output, rather than desktop screenshots. Their display prompt
uses the requested `arsh@Ubuntu-Book:/home/arsh/BIS`. The images do not establish
the machine's actual hostname or the date of execution.

## Dates and history

The lab dates are transcribed from the supplied handwritten index. Weekly
commits use those dates for both author and committer metadata. These are
backdated archival timestamps recording the supplied lab schedule, not
evidence that the files were created, executed or uploaded on those dates.
The repository and report were prepared and published on 8 December 2026.
The report commit retains today's date. The original branch history was
replaced to apply the archival dates consistently.

## Report and handwritten algorithms

The report follows the supplied cover, certificate, index and program sequence.
Each program contains its problem statement, matching handwritten algorithm,
complete code and output. Week 2 includes both PSO scan fragments in order.
The original photographed notebook content is preserved. Any handwriting
already cut off at the source image edges remains as supplied.

## Verification

All seven programs were executed successfully in Ubuntu. The GA result matches
the exhaustive optimum over its integer domain. The ACO tour is closed, visits
every city once and matches an exhaustive TSP calculation. The remaining
algorithms return finite solutions within their bounds and improve on their
initial best objective. See [verification.json](verification.json) for results.
The GEA coordinate encoding has finite resolution, so it cannot express exact
zero; its final result reaches the nearest representable coordinates.
