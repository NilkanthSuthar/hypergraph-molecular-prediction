"""
Hypergraph Neural Networks for Molecular Property Prediction

This package implements two hypergraph neural network approaches for molecular property prediction:
1. K-Clique-Based Model: Uses dense subgraphs (k-cliques) within molecular structures as hyperedges
2. Functional Group-Oriented Model: Uses recognized functional groups and structural motifs as hyperedges

Author: Nilkanth Suthar
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Nilkanth Suthar"
__email__ = "nilkanthsuthar@protonmail.com"

from .utils import (
    safe_parse_smiles,
    safe_compute_descriptors,
    default_descriptors,
    create_empty_heterograph,
    FUNCTIONAL_GROUPS
)

__all__ = [
    "safe_parse_smiles",
    "safe_compute_descriptors", 
    "default_descriptors",
    "create_empty_heterograph",
    "FUNCTIONAL_GROUPS"
]
