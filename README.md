# Canadian population allocation visuals

Standalone visualizations of proposed population-based inventory allocation weights for all 10 Canadian provinces and 3 territories, using Statistics Canada 2021 Census data.

## PNG images

View [all 15 PNG charts](population-visuals/images) directly on GitHub: two Canada-wide comparisons and 13 location breakdowns.

![Broad scope comparison](population-visuals/images/01-broad-scope-comparison.png)

To regenerate images: `python3 population-visuals/scripts/export_images.py` (requires matplotlib and numpy).

## Interactive versions (optional)

Download this repository and open [population-visuals/dashboard.html](population-visuals/dashboard.html) in a browser. All chart data and code are embedded; no server, installation, API key, or internet connection is needed. Source links require internet access.

- [Broad-scope comparison](population-visuals/01-broad-scope-comparison.html): stacked allocation bars across 13 locations.
- [Group heatmap](population-visuals/02-group-heatmap.html): final allocation weights by group and location.
- [Location explorer](population-visuals/03-location-explorer.html): select a location and parent scope.

GitHub displays HTML source rather than running these files; download them to use the interactive charts.

## Data and methodology

[Full data](provincial-population-benchmarks/data/province-territory-scope-weights.csv) contains 299 rows, definitions, counts, population percentages, normalized weights, and source links. [Methodology](provincial-population-benchmarks/README.txt) explains the hierarchy and limitations. Source extracts, table metadata, and validation results are retained under `provincial-population-benchmarks/sources/`.

These are **planning weights, not mutually exclusive population shares or observed charity coverage**. Each location is normalized independently. Within-parent weights divide each count by the sum of selected sibling counts; the full allocation weight multiplies that share by the parent weight. No logarithmic transformation is used.

Scopes overlap. Some child groups overlap and do not exhaust their parent, particularly newcomers/refugees and the selected racialized/origin focuses. The hierarchy therefore reflects a planning convention. Census 2021 counts do not describe the current 2026 population. This is an independent working analysis, not an official Canadian Heritage allocation model or endorsement.

Uploaded PDFs are not included. Inventory data, verification decisions and gap analysis are available in the sections below.

## Rebuild

Python 3 and its standard library are sufficient:

```sh
python3 provincial-population-benchmarks/scripts/build.py
python3 population-visuals/scripts/build.py
```

The first command rebuilds weights from the retained source extracts and checks the hierarchy. The second builds four offline HTML files and a local ZIP. Bulk-source extraction is optional; `extract.py` expects the corresponding Statistics Canada ZIP downloads in the sources folder. See the source manifest for table references.

Source data: Statistics Canada, 2021 Census of Population. Consult the original sources and Statistics Canada terms for reuse of their data.

## Inventory scope analysis

[First analysis: CSVs, PNG charts and methodology](scope-analysis/README.md). Compares local and national inventories separately, retaining unresolved allocation shares.

## Completed flagged-entry verification

[Review, findings and methodology](verified-inventory-review/READ-ME.txt)

All 68 flagged entries have closed decisions: 65 retained with supported tags, one duplicate merged and two removed for insufficient evidence. Five additional scope cases were reviewed. The other 216 original records were carried forward rather than freshly web-verified.

- [Verification decisions and sources](verified-inventory-review/data/verification-decisions.csv)
- [Active inventory](verified-inventory-review/data/active-inventory.csv): 286 organizations, including two verified multi-province organizations kept separate from the single-scope comparisons.
- [Updated group comparisons](verified-inventory-review/data/group-comparisons.csv) and [priority gaps](verified-inventory-review/data/priority-gaps.csv)
- [15 researched candidate additions](verified-inventory-review/data/gap-candidates.csv), kept separate from the baseline
- [Three standalone PNG charts](verified-inventory-review/charts)

These findings describe inventory composition under the stated planning assumptions, not measured service capacity or proven unmet needs. Removed records and reasons remain in the audit trail.
