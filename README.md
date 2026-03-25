# Hyperspectral Image (HSI) Processing Pipeline

A containerized, expert-level scientific Python pipeline for processing hyperspectral data. This project implements dimensionality reduction and unsupervised spectral classification on the classic **Washington DC Mall** hyperspectral dataset.

![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Podman](https://img.shields.io/badge/podman-compose-purple.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🚀 Overview

This pipeline is designed for reproducible scientific analysis of high-dimensional remote sensing data. It transforms raw hyperspectral cubes into actionable classification maps and high-contrast visualizations.

### Key Features
- **Robust Ingestion:** Efficiently reads multi-band GeoTIFFs using the `spectral` (SPy) and `tifffile` libraries.
- **Dimensionality Reduction:** Uses **Principal Component Analysis (PCA)** to compress 200+ spectral bands into the most statistically significant components.
- **Unsupervised Classification:** Implements **K-Means Clustering** to algorithmically identify material classes (e.g., vegetation, water, urban structures).
- **Headless Visualization:** Generates publication-quality false-color composites and classification maps using a non-interactive Matplotlib backend.

## 🛠 Tech Stack
- **Core:** Python 3.11
- **Libraries:** `spectral`, `numpy`, `scikit-learn`, `matplotlib`, `tifffile`
- **Containerization:** Podman & Podman-Compose

## 📂 Project Structure
```text
.
├── src/
│   ├── main.py           # CLI Orchestrator
│   ├── data_io.py        # HSI Ingestion Logic
│   ├── processing.py     # PCA & K-Means Implementation
│   └── visualization.py  # Headless Plotting
├── Dockerfile            # Science-ready environment
├── docker-compose.yml    # Development workflow
├── requirements.txt      # Python dependencies
└── progress_log.md       # Development history
```

## 🚦 Getting Started

### Prerequisites
- [Podman](https://podman.io/)
- [Podman-Compose](https://github.com/containers/podman-compose)

### Installation & Execution

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/cory-garms/hsi-pipeline.git
   cd hsi-pipeline
   ```

2. **Initialize Environment:**
   ```bash
   podman-compose up -d
   ```

3. **Run the Pipeline:**
   ```bash
   podman-compose exec hsi-env python3 src/main.py \
     --input data/Hyperspectral_Project/dc.tif \
     --pca-components 3 \
     --clusters 5 \
     --output-dir outputs/
   ```

## 📊 Scientific Context

### Dimensionality Reduction (PCA)
Hyperspectral data contains hundreds of contiguous bands, many of which are highly correlated. PCA reduces this redundancy by projecting the data onto orthogonal eigenvectors. This maximizes variance in a few "principal components," which are then used for visualization and further analysis.

### Spectral Angle & Clustering
The pipeline identifies unique spectral signatures using Euclidean distance in the spectral domain (K-Means). This allows for the segmentation of the Washington DC Mall scene without requiring labeled training data.

## 📝 License
Distributed under the MIT License. See `LICENSE` for more information.

---
*Created by [Cory Glenn Garms, Ph.D.](https://corygarms.com)*
