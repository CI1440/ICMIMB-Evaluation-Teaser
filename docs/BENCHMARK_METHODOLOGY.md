# Benchmark methodology

## Scope

Measurements are from the public synthetic demonstration simulator only. They do not establish the performance, security, reliability, or correctness of the private ICMIMB architecture. They are not production throughput or latency guarantees.

## Procedure

`python -m teaser.verify --iterations N` evaluates each frozen scenario once to produce the actual-versus-expected comparison and then performs the remaining iterations per scenario. For `N=500`, the latency sample contains 5000 calls (10 cases × 500 iterations). Each call is timed locally with `time.perf_counter_ns()`. The run is single-process and uses no warm-up, hardware normalization, statistical confidence interval, or remote service.

The manifest reports:

- Median latency over the collected calls.
- 95th-percentile latency using the sorted sample at index `int(0.95 * (n - 1))` (zero-based; no interpolation).
- Maximum observed latency, which can include scheduler or host interruptions.
- Iterations per case, Python version, platform string, and UTC timestamp.

The measured values vary with host hardware, load, interpreter, and environment. Compare only runs with their full environment and configuration recorded. Correctness verdicts are separate from timing.

## Limitations

This is a small synthetic workload with ten frozen scenarios and a limited set of three injected defects. It is not representative of a production workload and is not an independent benchmark of private ICMIMB. No performance, security, reliability, or production-readiness guarantee is made.
