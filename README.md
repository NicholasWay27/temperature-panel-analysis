# Does changing geographic coverage alter a temperature trend?

When countries and territories enter or leave a dataset, the annual median can move simply because the mix of places changed. How sensitive is the estimated trend to that choice?

**The two estimates differ by 0.005°C per decade.** Across 1961–2022 the median anomaly rose by an estimated 0.244°C per decade for the 158 places with complete observations, versus 0.249°C using every place observed each year.

![Annual median temperature anomalies from 1961 to 2022 under fixed and varying coverage. The lines track each other closely.](comparison.svg)

| Coverage rule | Places per year | Trend per decade | Change between ten-year averages |
|---|---:|---:|---:|
| Same places every year | 158 | +0.244°C | +1.236°C |
| All available each year | 185–217 | +0.249°C | +1.267°C |

The last column compares 2013–2022 with 1961–1970. Changing to five-year windows puts the fixed-panel difference at +1.362°C. Fifteen-year windows give +1.126°C. In this dataset, window length has a larger effect on that comparison than the coverage rule.

## Method

1. Check geographic keys, Celsius units and the 1951–1980 reference period. Of 225 geographic records, 67 are missing at least one observation.
2. Take the unweighted median of annual temperature anomalies across places under each rule. No missing values are imputed. Each place counts once regardless of area or population.
3. Compute the slope for all 1,891 pairs of years, then multiply the median slope by ten. This Theil–Sen estimate is less sensitive to extreme individual years than an endpoint difference.
4. Compare the average annual median in the first and final 5, 10 and 15 years.

The original Penn State STAT 464 project used Page’s ordered alternatives test. This AI-assisted Python reanalysis emphasizes magnitude and coverage sensitivity. Adjacent years may be correlated. Window comparisons describe sensitivity, not sampling uncertainty. Excluding incomplete series can favor places with stable reporting. The geographic median does not estimate global area-weighted warming.

## Reproduce

Use Python 3.12.4 with the standard library. Run `python analyze.py` to rebuild [results.json](results.json) from [annual medians and counts](summary.json). Run `python -m unittest -v` to test coverage rules, trend units and saved results. To repeat the input audit, run `python analyze.py --source PATH` in a scratch copy with an authorized external CSV containing ISO3, Unit, Indicator and F1961 through F2022. This regenerates both files.

## Contribution and attribution

I studied ordered temperature trends in STAT 464. This version adds the fixed-panel comparison and sensitivity analysis. It uses a course copy of Climate Change Indicators. Its source field cites FAO, FAOSTAT Climate Indicators, Temperature change, accessed March 28, 2023, and identifies CC BY-NC-SA 3.0 IGO. The two median series and counts are derived summaries. The original dataset, assignment and slides are excluded. Confirm the extract’s provenance, course permission and attribution and license requirements before distribution.
