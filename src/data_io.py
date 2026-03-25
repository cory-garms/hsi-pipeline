import spectral
import numpy as np
import tifffile
from pathlib import Path
import os

def load_hsi_tif(file_path):
    """
    Loads a multi-band GeoTIFF file. Prefers spectral, falls back to tifffile.
    
    Args:
        file_path (str or Path): Path to the .tif file.
        
    Returns:
        tuple: (numpy.ndarray, dict) - The data cube and metadata.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Try spectral first (as per requirements)
    try:
        img = spectral.open_image(str(path))
        data = img.load()
        metadata = {
            "nbands": img.nbands,
            "nrows": img.nrows,
            "ncols": img.ncols,
            "bands": img.bands,
            "metadata": img.metadata
        }
        return data, metadata
    except Exception:
        # Fallback to tifffile for robust multi-band support
        try:
            with tifffile.TiffFile(str(path)) as tif:
                data = tif.asarray()
                # Tifffile often loads as (B, R, C) or (R, C, B)
                # Ensure it's (R, C, B) for our pipeline
                if data.ndim == 3:
                    if data.shape[0] < data.shape[2]: # Likely (B, R, C)
                        data = np.moveaxis(data, 0, -1)
                
                metadata = {
                    "nbands": data.shape[2] if data.ndim == 3 else 1,
                    "nrows": data.shape[0],
                    "ncols": data.shape[1],
                    "source": "tifffile"
                }
                return data, metadata
        except Exception as e:
            raise RuntimeError(f"Failed to load HSI data with both spectral and tifffile: {e}")

if __name__ == "__main__":
    # Test loading
    test_path = "/app/data/Hyperspectral_Project/dc.tif"
    if os.path.exists(test_path):
        data, meta = load_hsi_tif(test_path)
        print(f"Loaded HSI Cube: {data.shape}")
        print(f"Metadata: {meta['nbands']} bands, {meta['nrows']}x{meta['ncols']}")
