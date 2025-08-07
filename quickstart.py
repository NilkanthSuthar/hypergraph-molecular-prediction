#!/usr/bin/env python3
"""
Quick start script for Hypergraph Neural Networks for Molecular Property Prediction

This script demonstrates basic usage of the hypergraph molecular prediction models.
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.utils import safe_parse_smiles, safe_compute_descriptors, FUNCTIONAL_GROUPS
    import json
    import pandas as pd
except ImportError as e:
    print(f"Missing dependencies: {e}")
    print("Please install required packages with: pip install -r requirements.txt")
    sys.exit(1)

def main():
    """
    Quick demonstration of the molecular processing capabilities.
    """
    print("Hypergraph Neural Networks for Molecular Property Prediction")
    print("=" * 60)
    
    # Example molecules
    molecules = [
        ("Ethanol", "CCO"),
        ("Aspirin", "CC(=O)OC1=CC=CC=C1C(=O)O"),
        ("Caffeine", "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"),
        ("Benzene", "c1ccccc1")
    ]
    
    print("\nProcessing example molecules:")
    print("-" * 40)
    
    for name, smiles in molecules:
        print(f"\n{name}: {smiles}")
        
        # Parse molecule
        mol = safe_parse_smiles(smiles)
        if mol is None:
            print(f"  Failed to parse {name}")
            continue
            
        # Compute descriptors
        descriptors = safe_compute_descriptors(mol)
        if descriptors is None:
            print(f"  Failed to compute descriptors for {name}")
            continue
            
        # Show some key properties
        print(f"  Molecular Weight: {descriptors.get('MolWt', 'N/A'):.2f}")
        print(f"  LogP: {descriptors.get('MolLogP', 'N/A'):.2f}")
        print(f"  TPSA: {descriptors.get('TPSA', 'N/A'):.2f}")
        print(f"  Rotatable Bonds: {descriptors.get('NumRotatableBonds', 'N/A')}")
    
    print(f"\nAvailable functional groups for hypergraph construction:")
    print("-" * 50)
    for i, (name, pattern) in enumerate(FUNCTIONAL_GROUPS.items(), 1):
        print(f"  {i:2d}. {name:15s} - {pattern}")
    
    print(f"\nProject structure:")
    print("-" * 20)
    print("  src/           - Source code")
    print("  notebooks/     - Jupyter notebooks with implementations")
    print("  data/          - Dataset files")
    print("  results/       - Model outputs and visualizations")
    print("  models/        - Saved model weights")
    
    print(f"\nNext steps:")
    print("-" * 15)
    print("  1. Open 'notebooks/kclique_hgnn.ipynb' for k-clique model")
    print("  2. Open 'notebooks/functional_group_hgnn.ipynb' for functional group model")
    print("  3. Check 'results/' directory for pre-computed results")
    print("  4. Read CONTRIBUTING.md if you want to contribute")
    
    # Check if results exist
    results_file = os.path.join("results", "results.json")
    if os.path.exists(results_file):
        print(f"\nCurrent model performance:")
        print("-" * 30)
        try:
            with open(results_file, 'r') as f:
                results = json.load(f)
            print(f"  ROC AUC: {results.get('roc_auc', 'N/A'):.3f}")
            print(f"  PR AUC:  {results.get('pr_auc', 'N/A'):.3f}")
            print(f"  Accuracy: {results.get('accuracy', 'N/A'):.3f}")
        except Exception as e:
            print(f"  Error loading results: {e}")
    
    print(f"\nHappy molecular modeling!")

if __name__ == "__main__":
    main()
