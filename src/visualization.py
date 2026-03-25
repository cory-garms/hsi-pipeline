import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Force headless Matplotlib for containerized environments
plt.switch_backend('Agg')

def save_hsi_composite(pca_data, output_path, title="PCA Composite"):
    """
    Saves a false-color composite from PCA results.
    
    Args:
        pca_data (numpy.ndarray): PCA-reduced data (rows, cols, >=3 components).
        output_path (str or Path): File to save the plot.
        title (str): Plot title.
    """
    if pca_data.shape[2] < 3:
        raise ValueError("PCA data must have at least 3 components for RGB composite.")
    
    # Take the first 3 components and normalize to 0-1 for RGB display
    rgb = pca_data[:, :, :3].copy()
    for i in range(3):
        min_val = np.min(rgb[:, :, i])
        max_val = np.max(rgb[:, :, i])
        rgb[:, :, i] = (rgb[:, :, i] - min_val) / (max_val - min_val)
    
    plt.figure(figsize=(10, 8))
    plt.imshow(rgb)
    plt.title(title)
    plt.axis('off')
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved PCA Composite: {output_path}")

def save_classification_map(labels, output_path, n_clusters, title="Spectral Classification"):
    """
    Saves a classification map using a categorical color palette (e.g., viridis/magma).
    """
    plt.figure(figsize=(10, 8))
    # Use a specific colormap that provides good contrast for remote sensing
    plt.imshow(labels, cmap='viridis')
    plt.title(title)
    plt.colorbar(label='Class ID', ticks=range(n_clusters))
    plt.axis('off')
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved Classification Map: {output_path}")
