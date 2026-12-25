# How much does the temperature trend depend on which places reported?

I studied ordered temperature changes in Penn State STAT 464 using Page’s test. When I returned to the data, I wanted a number I could interpret in degrees per decade. I also wanted to check whether changes in reporting coverage could explain the trend.

**Keeping the same 158 places every year gave a trend of +0.244°C per decade.** Using every available place gave +0.249°C. The two estimates stayed close even as annual coverage ranged from 185 to 217 places.

![Annual median temperature anomalies from 1961 to 2022 under fixed and varying coverage. The lines track each other closely.](comparison.svg)

| Coverage rule | Places per year | Trend per decade | Change between ten-year averages |
|---|---:|---:|---:|
| Same places every year | 158 | +0.244°C | +1.236°C |
| All available each year | 185–217 | +0.249°C | +1.267°C |

## The endpoints mattered more for the before-and-after comparison

The last column compares the average annual median in 2013–2022 with 1961–1970. Switching coverage rules changed this difference by 0.031°C. Holding the panel fixed and changing the window length moved it from +1.126°C with 15-year windows to +1.362°C with five-year windows.

I’d report the full-period slope alongside those contrasts. They answer different questions, and endpoint averages depend on which years happen to be included.

## Estimating the slope

Of 225 geographic records, 67 lacked at least one value. I checked the geographic keys, Celsius units and 1951–1980 reference period. For each year from 1961 to 2022, I took the median anomaly across reporting places under each rule, without filling gaps.

I took the median of all 1,891 pairwise slopes to get the Theil–Sen estimate, then multiplied by ten for a decadal rate. This limits the leverage of an unusual endpoint. Each place counts once, so a small territory has the same weight as a large country. The result describes the median place. An area-weighted global estimate would require other weights.

Consistent reporters may differ from places with missing years. Adjacent years can also be correlated. The window comparisons measure sensitivity and provide no sampling interval.

## Reproduce

Use Python 3.12.4 with the standard library. Run `python analyze.py` to rebuild [results.json](results.json) from [annual medians and counts](summary.json). Run `python -m unittest -v` to test coverage rules, trend units and saved results. To repeat the input audit, run `python analyze.py --source PATH` in a scratch copy with an authorized external CSV containing ISO3, Unit, Indicator and F1961 through F2022. This regenerates both files.

## Source and contribution

I extended my original analysis with the two coverage rules and the window comparison, using AI assistance for the Python analysis. The course copy of *Climate Change Indicators* credits FAO, FAOSTAT Climate Indicators, Temperature change, accessed March 28, 2023, and lists CC BY-NC-SA 3.0 IGO. The included median series and counts are derived summaries. The license identification comes from that extract.
