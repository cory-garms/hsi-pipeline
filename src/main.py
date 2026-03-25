import argparse
import sys
from pathlib import Path
from data_io import load_hsi_tif
from processing import run_pca, run_kmeans
from visualization import save_hsi_composite, save_classification_map

def main():
    parser = argparse.ArgumentParser(description="Hyperspectral Image (HSI) Processing Pipeline")
    parser.add_argument("--input", type=str, required=True, help="Path to input HSI (.tif) file")
    parser.add_argument("--pca-components", type=int, default=3, help="Number of PCA components")
    parser.add_argument("--clusters", type=int, default=5, help="Number of clusters for K-Means")
    parser.add_argument("--output-dir", type=str, default="outputs", help="Directory for output plots")
    
    args = parser.parse_args()
    
    output_path = Path(args.output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"--- Starting HSI Pipeline ---")
    print(f"Target: {args.input}")
    
    # 1. Ingestion
    try:
        data, meta = load_hsi_tif(args.input)
        print(f"Loaded HSI Cube: {data.shape}")
    except Exception as e:
        print(f"Error loading HSI data: {e}", file=sys.stderr)
        sys.exit(1)
        
    # 2. PCA
    print(f"Running PCA (Components: {args.pca_components})...")
    pca_reduced = run_pca(data, n_components=args.pca_components)
    
    # 3. K-Means Classification
    print(f"Running K-Means Classification (Clusters: {args.clusters})...")
    labels = run_kmeans(pca_reduced, n_clusters=args.clusters)
    
    # 4. Visualization
    pca_plot_path = output_path / "pca_composite.png"
    class_plot_path = output_path / "classification_map.png"
    
    print(f"Generating visualizations in {args.output_dir}...")
    save_hsi_composite(pca_reduced, pca_plot_path, title=f"HSI PCA Composite (N={args.pca_components})")
    save_classification_map(labels, class_plot_path, n_clusters=args.clusters, title=f"HSI Spectral Classification (K={args.clusters})")
    
    print(f"--- Pipeline Finished Successfully ---")

if __name__ == "__main__":
    main()
