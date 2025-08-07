# Hypergraph Neural Networks for Molecular Property Prediction

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyTorch](https://img.shields.io/badge/PyTorch-1.12+-red.svg)](https://pytorch.org/)
[![DGL](https://img.shields.io/badge/DGL-1.0+-green.svg)](https://www.dgl.ai/)
[![Research Paper](https://img.shields.io/badge/Research%20Paper-Available-brightgreen.svg)](paper/)

This repository contains the implementation of two distinct hypergraph neural network approaches for molecular property prediction: a k-clique-based dense subgraph method and a functional group-oriented hypergraph construction technique.

## Overview

Both models leverage hypergraph structures to capture higher-order molecular interactions essential for accurate toxicity prediction. Traditional Graph Neural Networks (GNNs) are limited to pairwise interactions, while our hypergraph approaches can model complex multi-atom interactions that are crucial for predicting molecular properties.

## Project Structure

```
├── src/                          # Source code
│   ├── __init__.py              # Package initialization
│   └── utils.py                 # Utility functions and hypergraph construction
├── notebooks/                   # Jupyter notebooks
│   ├── kclique_hgnn.ipynb      # K-clique based model implementation
│   ├── functional_group_hgnn.ipynb  # Functional group based model
│   └── utils.ipynb             # Utility functions exploration
├── paper/                       # Research paper and documentation
│   ├── Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf  # Research paper
│   └── README.md               # Paper details and abstract
├── data/                        # Data files
│   └── chembl_dataset.csv      # ChEMBL dataset
├── results/                     # Model outputs and visualizations
│   ├── results.json            # Performance metrics
│   ├── roc_curve.png           # ROC curve visualization
│   ├── pr_curve.png            # Precision-Recall curve
│   └── training_history.png    # Training progress
├── models/                      # Saved model files
│   └── drug_discovery_hgnn.pt  # Trained model weights
├── requirements.txt             # Python dependencies
├── setup.py                    # Package installation script
├── .gitignore                  # Git ignore file
├── LICENSE                     # MIT License
└── README.md                   # This file
```

## Key Features

### K-Clique-Based Model
- Uses dense subgraphs (k-cliques) within molecular structures as hyperedges
- Represents molecules as a heterogeneous hypergraph with three distinct node types: atoms, functional groups, and cliques
- Utilizes heterogeneous message passing layers for information propagation across different node and edge types
- Implements global attention pooling to generate fixed-size representations for entire molecules

### Functional Group-Oriented Model
- Constructs hyperedges using recognized functional groups, ring systems, and pharmacophore patterns
- Identifies 18 common functional groups and structural motifs using SMARTS pattern matching
- Extracts ring information to identify both aromatic and aliphatic rings
- Uses a bipartite representation to connect atoms with their respective hyperedges

## Dataset

Both models were evaluated on the androgen receptor (NR-AR) pathway from the Tox21 dataset. The Tox21 dataset contains experimental activity data for approximately 10,000 compounds tested against the androgen receptor.

## Performance

The k-clique-based model achieved an ROC AUC of 0.894, outperforming the functional group-oriented approach which attained 0.825 AUC. The k-clique model showed superior performance across all evaluation metrics, including PR AUC, accuracy, sensitivity/recall, and precision.

## Installation

### Prerequisites
- Python 3.8 or higher
- CUDA-compatible GPU (optional, for faster training)

### Quick Start

1. **Clone the repository:**
```bash
git clone https://github.com/NilkanthSuthar/hypergraph-molecular-prediction.git
cd hypergraph-molecular-prediction
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install the package in development mode:**
```bash
pip install -e .
```

5. **Test the installation:**
```bash
python quickstart.py
```

This will show you example usage and verify that the basic functionality works.

### Alternative Installation
You can also install directly from the repository:
```bash
pip install git+https://github.com/NilkanthSuthar/hypergraph-molecular-prediction.git
```

## Usage

### Quick Start with Notebooks

The easiest way to get started is by exploring the Jupyter notebooks:

1. **K-Clique Model:** Open `notebooks/kclique_hgnn.ipynb` to see the k-clique-based approach
2. **Functional Group Model:** Open `notebooks/functional_group_hgnn.ipynb` for the functional group approach
3. **Utilities:** Explore `notebooks/utils.ipynb` for hypergraph construction utilities

### Using the Python API

```python
# Import utilities
from src.utils import safe_parse_smiles, create_empty_heterograph, FUNCTIONAL_GROUPS

# Parse a molecule
mol = safe_parse_smiles("CCO")  # Ethanol

# Create molecular descriptors
from src.utils import safe_compute_descriptors
descriptors = safe_compute_descriptors(mol)
```

### Dataset

The project uses the androgen receptor (NR-AR) pathway from the Tox21 dataset, containing experimental activity data for approximately 10,000 compounds tested against the androgen receptor.

**Data Access:**
- The dataset is automatically downloaded from ChEMBL API
- Processed data is saved in `data/chembl_dataset.csv`
- Pre-computed results are available in `results/results.json`

## Results

Our comparative analysis demonstrates the effectiveness of hypergraph neural networks for molecular property prediction:

| Model | ROC AUC | PR AUC | Accuracy | Key Features |
|-------|---------|--------|----------|--------------|
| **K-Clique HGNN** | **0.894** | **0.937** | **84.8%** | Dense subgraph detection, heterogeneous message passing |
| Functional Group HGNN | 0.825 | 0.863 | 78.2% | SMARTS pattern matching, computational efficiency |

### Visualizations

The `results/` directory contains:
- **ROC Curve:** Model performance visualization
- **PR Curve:** Precision-recall analysis  
- **Training History:** Loss and accuracy progression
- **Results JSON:** Detailed metrics and example predictions

## Findings

Our comparative analysis revealed that:

1. The method of hyperedge construction significantly impacts model effectiveness
2. The k-clique model better captures pharmacophore patterns and structural motifs relevant to receptor binding
3. The functional group-oriented approach offers computational advantages with a more straightforward implementation
4. The optimal clique size for the k-clique model was k=3, suggesting that triplet-based interactions capture an ideal level of molecular substructure

## Computational Requirements

The k-clique model requires more computational resources, particularly for preprocessing (k-clique detection), which takes 1.82x longer than the functional group model. The increased preprocessing cost stems from the computational complexity of k-clique detection, which scales exponentially with clique size in the worst case.

## Future Directions

- Adaptive hyperedge construction that determines the appropriate clique size based on local molecular structure
- Learned hyperedge selection using attention mechanisms or graph neural networks
- Integration of 3D conformational information to capture spatial arrangements of atoms
- Multi-task learning to simultaneously predict activity across multiple related targets

## Research Paper

This work is documented in our research paper:

**"Hypergraph Neural Networks for Molecular Property Prediction"**  
*Nilkanth Suthar et al.*

**Status:** Manuscript completed (unpublished)  
**Paper:** Available in [`paper/Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf`](paper/Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf)  
**Details:** See [`paper/README.md`](paper/README.md) for abstract and technical details

The paper provides comprehensive analysis of both hypergraph approaches, theoretical foundations, experimental methodology, and detailed performance comparisons on the Tox21 dataset.

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## Citation

If you use this work in your research, please cite:

```bibtex
@misc{hypergraph_molecular_prediction_2025,
  title={Hypergraph Neural Networks for Molecular Property Prediction},
  author={Suthar, Nilkanth and Khatri, Sachi and Dobariya, Dhruvi and Singh, Dev Preeth and Arora, Ishmeet Singh},
  year={2025},
  url={https://github.com/NilkanthSuthar/hypergraph-molecular-prediction}
}
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## References

1. Huang, R., Xia, M., Nguyen, D. T., Zhao, T., Sakamuru, S., Zhao, J., ... & Simeonov, A. (2016). Tox21Challenge to build predictive models of nuclear receptor and stress response pathways as mediated by exposure to environmental chemicals and drugs. Frontiers in Environmental Science, 3, 85.

2. Feng, Y., You, H., Zhang, Z., Ji, R., & Gao, Y. (2019). Hypergraph neural networks. In Proceedings of the AAAI Conference on Artificial Intelligence (Vol. 33, No. 01, pp. 3558-3565).

3. Wu, Z., Ramsundar, B., Feinberg, E. N., Gomes, J., Geniesse, C., Pappu, A. S., ... & Pande, V. (2018). MoleculeNet: A benchmark for molecular machine learning. Chemical Science, 9(2), 513-530.
