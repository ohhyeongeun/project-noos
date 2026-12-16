# Primary source audit for v0.2

- Prša et al. (2016), [IAU 2015 Resolution B3 nominal quantities](https://arxiv.org/abs/1605.09788).
  Supports the nominal solar luminosity of 3.828e26 W used only in the historical baseline.
  The 1% capture and 30% conversion are scenario assumptions, not sourced measurements.
- [NIST CODATA 2022 constants](https://pml.nist.gov/cuu/pdf/wallet_2022.pdf).
  Supports Stefan–Boltzmann constant 5.670374419…e−8 W m⁻² K⁻⁴. The illustrative
  radiator area, emissivity and temperature are not NIST engineering recommendations.
- Wright (2023), [radiation thermodynamics and Dyson spheres](https://arxiv.org/abs/2309.06564)
  ([published DOI](https://doi.org/10.3847/1538-4357/acf44f)).
  Context for the difference between energy dissipated locally and work exported;
  the v0.2 model does not reproduce the paper's designs or conclusions.
- Landauer (1961), [irreversibility and heat generation](https://doi.org/10.1147/rd.53.0183),
  and Lloyd (2000), [physical limits to computation](https://www.nature.com/articles/35023282).
  Bibliographic records located. Neither sets the scenario's operations/s or
  implies a conversion from a generic operation to a person. No such numerical
  parameter is imported.
- Remaining candidate literature in the original reading list is not certified
  by this audit. No systematic review or full-text replication was completed.

