SpatialCOC 2.0
==============

SpatialCOC integrates two omics modalities measured at the same spatial locations.
Spatial Continuous Mapping (SCM) reconstructs each modality from spatial coordinates.
Cross-Omics Correction (COC) learns correlated representations of the two modalities.

.. image:: Figures/SpatialCOC_Framework.png
   :width: 100%
   :alt: SpatialCOC Framework
   :align: center

To run the notebooks locally, download the
`SpatialCOC repository <https://github.com/xjtu-omics/SpatialCOC>`_.
Use the tutorials to train SpatialCOC or the reproduction guides
to explore the saved results from the paper.

.. toctree::
   :maxdepth: 1
   :caption: Preparation

   Installation <Preparation/Installation>
   Data Preparation <Preparation/0_Data_Preparation>
   Getting Started <Preparation/0_Getting_Started>

.. toctree::
   :maxdepth: 1
   :caption: Tutorials

   Tutorial 1: Spatial Scenarios <Tutorials/Tutorial_1_Spatial_Scenarios>
   Tutorial 2: Noise Combinations <Tutorials/Tutorial_2_Noise_Combinations>
   Tutorial 3: Mouse Brain <Tutorials/Tutorial_3_Mouse_Brain>
   Tutorial 4: Mouse Spleen <Tutorials/Tutorial_4_Mouse_Spleen>
   Tutorial 5: Mouse Thymus <Tutorials/Tutorial_5_Mouse_Thymus>

.. toctree::
   :maxdepth: 1
   :caption: Reproduction

   Simulated Datasets <Reproduction/Simulated_Datasets>
   Mouse Brain <Reproduction/Mouse_Brain>
   Mouse Spleen <Reproduction/Mouse_Spleen>
   Mouse Thymus <Reproduction/Mouse_Thymus>

Reference
---------

Li, M., Sun, P., Luo, Y. *et al.* SpatialCOC: an integrative
framework for spatial continuous mapping and cross-omics correction
in spatial multi-omics data. *Nature Communications* (2026).
`doi:10.1038/s41467-026-71882-2 <https://doi.org/10.1038/s41467-026-71882-2>`_.

Contact
-------

Mingxuan Li | 3123154029@stu.xjtu.edu.cn |
`GitHub Issues <https://github.com/xjtu-omics/SpatialCOC/issues>`_