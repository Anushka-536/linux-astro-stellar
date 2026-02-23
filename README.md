# Linux-Based Parallel Pipeline for Stellar Density Analysis (SDSS)

## Overview
This project implements a Linux-based data processing pipeline to analyze stellar density proxies from SDSS FITS images. The pipeline benchmarks single-threaded, multithreaded, and multiprocessing execution strategies under Linux (WSL2) to study performance trade-offs in CPU-bound astronomy workloads.

## Methods
- Downloaded SDSS cutouts using Astroquery/SkyView  
- Processed FITS images with Astropy and NumPy  
- Counted stellar detections as a proxy for surface density  
- Implemented three execution modes:
  - Single-threaded  
  - Multithreaded (Python threading)  
  - Multiprocessing (Python multiprocessing)

## Performance Evaluation

| Method        | Real Time (avg of 3 runs) |
|---------------|----------------------------|
| Single-thread | ~5.47 s                    |
| Threads       | ~4.99 s                    |
| Processes     | ~5.43 s                    |

The threaded implementation did not provide consistent speedup due to Python’s Global Interpreter Lock (GIL) for CPU-bound workloads. Multiprocessing enabled multi-core utilization (verified using `htop` and `ps`), but wall-clock speedups were limited for small workloads under WSL and `/mnt/c` filesystem overhead.

## Conclusion
This pipeline demonstrates a scalable foundation for stellar density analysis. Future extensions can incorporate kinematic data (e.g., Gaia) to study stellar dynamics and constrain dark matter halo profiles.

## How to Run

```bash
python src/download_sdss.py
python src/run_single.py
python src/run_threads.py
python src/run_processes.py
