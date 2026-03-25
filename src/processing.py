import numpy as np
import spectral
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

def run_pca(hsi_data, n_components=3):
    """
    Applies Principal Component Analysis (PCA) to the HSI data cube.
    
    Mathematics:
    1. Reshape the 3D cube (R, C, B) into a 2D matrix (N, B) where N = R*C.
    2. Compute the Covariance Matrix: C = (1/(N-1)) * X_centered.T @ X_centered.
    3. Perform Eigen-decomposition on C: C * v = lambda * v.
    4. Project the data onto the eigenvectors corresponding to the largest eigenvalues.
    
    Args:
        hsi_data (numpy.ndarray): HSI data cube (rows, cols, bands).
        n_components (int): Number of principal components to retain.
    
    Returns:
        numpy.ndarray: PCA reduced data (rows, cols, n_components).
    """
    rows, cols, bands = hsi_data.shape
    pixel_vectors = hsi_data.reshape(rows * cols, bands)
    
    pca = PCA(n_components=n_components)
    pca_result = pca.fit_transform(pixel_vectors)
    
    # Reshape back to 3D spatial dimensions
    return pca_result.reshape(rows, cols, n_components)

def run_kmeans(hsi_data, n_clusters=5):
    """
    Classifies pixels using K-Means clustering in the spectral domain.
    
    Args:
        hsi_data (numpy.ndarray): HSI data cube (can be PCA-reduced or raw).
        n_clusters (int): Number of clusters to identify.
        
    Returns:
        numpy.ndarray: Classification map (rows, cols).
    """
    rows, cols, bands = hsi_data.shape
    pixel_vectors = hsi_data.reshape(rows * cols, bands)
    
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(pixel_vectors)
    
    return labels.reshape(rows, cols)

def run_sam(hsi_data, reference_spectra):
    """
    Spectral Angle Mapper (SAM) implementation.
    
    Mathematics:
    theta = arccos( (X . R) / (||X|| * ||R||) )
    where X is the pixel vector and R is the reference spectrum.
    Calculates the 'angle' between a pixel and a known material spectrum.
    """
    # Placeholder for advanced spectral matching
    pass
