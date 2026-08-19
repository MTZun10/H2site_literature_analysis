# H2Site Literature Analysis

Code and analysis supporting the paper:

> Zun, M. T., & McLellan, B. C. (2026). Where in the World Should We Produce Green Hydrogen? An Objective First-Pass Site Selection. *Hydrogen*, 7(1), 11. https://doi.org/10.3390/hydrogen7010011

## Overview

This repository implements a decision support system (DSS) for identifying globally suitable locations for green hydrogen production from solar and wind resources. The framework applies objective, literature-derived indicator weighting — avoiding reliance on individual expert judgment — through two complementary methods:

- **Occurrence-based weighting**, which derives indicator importance from frequency of use across the site-selection literature
- **PageRank-based weighting**, which models indicators as nodes in a co-occurrence network and computes importance based on interconnectedness, capturing interdependencies that occurrence counts alone miss

The analysis draws on a systematic review of 32 studies on green hydrogen site suitability, from which 248 unique criteria were identified, filtered for measurability and global data availability, and reclassified into a structured indicator framework spanning economic, environmental, technical, social, and risk/safety criteria.

Four weighting scenarios are compared (occurrence-based, PageRank-based, equal weighting at the indicator level, and equal weighting at the criteria level), with results demonstrated through a case study applying the framework spatially in a GIS environment for Australia.


## Methodology Summary

1. **Indicator collation** — Systematic literature review to identify candidate indicators, filtered to retain only measurable, globally accessible criteria (excluding vague or data-inaccessible factors such as public satisfaction or ecological influence proxies).
2. **Reclassification** — Indicators harmonized and grouped into economic, environmental, technical, social, and risk/safety criteria.
3. **Weighting** — Two objective weighting methods applied:
   - Occurrence-based (frequency-driven)
   - PageRank-based (network centrality-driven, capturing indicator interdependence)
4. **Scenario analysis** — Four scenarios compared, contrasting bottom-up (indicator→criteria) and top-down (criteria→indicator) aggregation approaches against equal-weighting benchmarks.
5. **Case study** — Framework applied spatially to Australia using GIS-based exclusion and classification, demonstrating operational use as a first-pass global screening tool ahead of detailed spatial or techno-economic analysis.


## Citation

If you use this code or framework, please cite:

```bibtex
@article{zun2026hydrogen,
  title   = {Where in the World Should We Produce Green Hydrogen? An Objective First-Pass Site Selection},
  author  = {Zun, Moe Thiri and McLellan, Benjamin Craig},
  journal = {Hydrogen},
  volume  = {7},
  number  = {1},
  pages   = {11},
  year    = {2026},
  doi     = {10.3390/hydrogen7010011}
}
```

## Funding

This work was supported by JST SPRING, Grant Number JPMJSP2110.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
