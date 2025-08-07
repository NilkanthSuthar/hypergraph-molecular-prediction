# Research Paper

## Hypergraph Neural Networks for Molecular Property Prediction

**Authors:** Nilkanth Suthar, Sachi Khatri, Dhruvi Dobariya, Dev Preeth Singh, Ishmeet Singh Arora  
**Affiliation:** Department of Computer Science, University of Windsor, Windsor, Canada  
**Contact:** nilkanthsuthar@protonmail.com  
**Date:** 2025

### Abstract
This research presents a comprehensive study of hypergraph neural networks for molecular property prediction, introducing two novel approaches: k-clique-based and functional group-oriented hypergraph construction methods. The work demonstrates superior performance on the Tox21 androgen receptor dataset compared to traditional graph neural network approaches.

### Files in this Directory
- `Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf` - Complete research paper (unpublished manuscript)

### Key Contributions
1. Novel k-clique-based hypergraph construction for molecular graphs
2. Comparative analysis of hypergraph vs traditional GNN approaches  
3. Superior performance on Tox21 androgen receptor prediction (ROC AUC: 0.894)
4. Computational complexity analysis of different hyperedge construction methods

### Reproducibility
All experiments in the paper can be reproduced using the code in this repository:
- Main experiments: `notebooks/kclique_hgnn.ipynb` and `notebooks/functional_group_hgnn.ipynb`
- Results analysis: `results/` directory
- Raw data: `data/chembl_dataset.csv`

### Citation
```bibtex
@misc{suthar2025hypergraph,
  title={Hypergraph Neural Networks for Molecular Property Prediction},
  author={Suthar, Nilkanth and Khatri, Sachi and Dobariya, Dhruvi and Singh, Dev Preeth and Arora, Ishmeet Singh},
  year={2025},
  note={Unpublished manuscript},
  institution={University of Windsor},
  url={https://github.com/NilkanthSuthar/hypergraph-molecular-prediction}
}
```

### Links
- **Code Repository:** https://github.com/NilkanthSuthar/hypergraph-molecular-prediction
- **Paper PDF:** [Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf](Suthar_2025_Hypergraph_Neural_Networks_Molecular_Property_Prediction.pdf)
- **Contact:** nilkanthsuthar@protonmail.com
