# HANDOFF: Project 2 - Hyperspectral Image (HSI) Processing Pipeline

## Current State
- **Workspace:** `~/Sandbox/hsi-pipeline`
- **Environment:** Container boilerplate (`Dockerfile` and `docker-compose.yml` configured for Podman) and initial backend dependencies (`requirements.txt` with `spectral`, `numpy`, `scikit-learn`, `matplotlib`) have been generated.

## Next Agent Objectives
Your goal for the session is to review this architecture, ask the user for a sample dataset, and implement the core Python logic for the Hyperspectral Processing Pipeline inside the `src/` directory.

### Core Implementation Goals:
1. **Ingestion:** Read massive ENVI or multi-band GeoTIFF data cubes efficiently using the SPy (`spectral`) library.
2. **Dimensionality Reduction:** Implement Principal Component Analysis (PCA) to compress 200+ bands down to the most statistically significant components.
3. **Classification:** Execute a pixel-wise spectral algorithm (e.g., K-Means clustering or Spectral Angle Mapper) to algorithmically classify unique material spectra.
4. **Visualization:** Produce headless false-color RGB composites and classification map output PNGs directly from the numpy arrays using `matplotlib`.
5. **CLI Interface:** Tie the data flow together with an elegant `argparse` orchestration script (`main.py`).

## User Constraints (CRITICAL)
- **Core Rules:** Always refer to `~/Sandbox/website/GEMINI.md` for the user's high-level workflow preferences and persona matrix.
- **No Auto-Execute:** DO NOT automatically run destructive or background terminal commands. The user prefers to copy-paste cleanly-formatted bash blocks.
- **Containerization:** The user strictly prefers `podman-compose` over Docker for execution and testing isolated scientific runs. 
- **Scientific Polish:** Emphasize the mathematics behind the PCA or Spectral Angle formulas in the codebase comments. Adhere strictly to PEP 8 typing.
