# ECE444 PRA5 

## Functional Testing
Four text inputs (two fake and two real) were sent to the deployed REST API to verify correctness.
All four cases returned the correct prediction results.

## Latency / Performance Testing
Each of the 4 test cases was executed 100 times (400 total API calls).
Each run was timestamped and stored in CSV format with **exactly 100 rows per test case**.

CSV files are located in **tests/results/**


### Average Latency Results
| Test Case | Average Latency (ms) |
|----------|---------------------|
| fake_1 | 59.82 ms |
| fake_2 | 57.45 ms |
| real_1 | 56.58 ms |
| real_2 | 56.57 ms |

## Performance Visualization
A boxplot was generated to visualize performance for each test case:

![Latency Boxplot](PRA5_models/tests/results/latency_boxplot.png)

## Submission
A link to this GitHub repository has been submitted on Quercus.

