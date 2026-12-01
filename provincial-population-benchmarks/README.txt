PROVINCE AND TERRITORY POPULATION ALLOCATION WEIGHTS
2021 Census baseline | Prepared December 1, 2026

START HERE
data/province-territory-scope-weights.csv
  The full hierarchy for each of Canada's 10 provinces and 3 territories.
data/broad-scope-summary.csv
  Only the four broad scopes for each location, for easy comparison.
data/canada-comparison.csv
  National comparison calculated with the same source tables and method.

HOW TO READ THE WEIGHTS
Weight within parent: share of that parent scope's allocation, from 0 to 1.
Weight in location inventory: share of the location's entire allocation.
Final allocation row = Yes: use these rows for the smallest-level allocation.
Do not sum parents and children together.
The top-level weights and the final allocation weights each sum to 1 separately
within each province or territory. This does NOT allocate Canada's inventory
between provinces: a small territory and a large province each have their own
independent 100% distribution.

METHOD
Use local population counts divided by the local private-household census
population. Normalize sibling proportions by their sum. Multiply each child's
local weight by its parent's overall weight. A common local denominator means
this is equivalent to normalizing sibling counts.

The four broad scopes are Indigenous Peoples, racialized communities,
religious minority communities, and immigrants plus temporary residents.
The hierarchy is carried over from the agreed national file. No log transform.

MODEL LIMITATIONS
These are planning allocations, not a mutually exclusive population breakdown.
People overlap across the four scopes. Within other racialized communities,
the selected Asian, Arab, Latin American and Palestinian measures also overlap
and are not exhaustive. Asian and Palestinian figures use ethnic origin;
Black, Arab and Latin American figures use the census racialized classification.
Within immigrants, newcomer and refugee categories overlap, do not exhaust
immigrants, and cover different admission periods. The model allocates the
immigrant scope among these selected focuses; it does not estimate their share
of all immigrants. This choice can materially affect organization targets.

Religious affiliation does not capture all ethnoreligious identities. In
particular, the Jewish religion measure excludes some secular Jewish people.
Refugee figures cover permanent-resident admissions from 1980 to Census Day
2021, not all refugee-background people or current protection needs.
Newcomers are proxied by immigrants admitted in 2016-2021. Asylum claimants
are a separate subset of non-permanent residents.

Figures refer to residents in private households, not Canadian citizens only
or the entire census population including collective dwellings. Counts are
sample estimates rounded by Statistics Canada; different tables can differ
by five people. Published zero counts do not prove absence of a community.
Some reserves and settlements were incompletely enumerated. Small counts,
especially in territories, require caution. Normalization is mathematical,
not a departmental funding policy or a validated needs assessment.

SOURCE AND REPRODUCIBILITY FILES
sources/population-counts-and-sources.csv: selected counts, denominator,
  source URLs and selection/calculation for every row, including Canada.
sources/*-selected.json: extracted Statistics Canada records.
sources/validation-checks.csv: sibling and final-allocation sum checks.
scripts/extract.py: reads the six official downloadable CSV tables.
scripts/build.py: transforms the extracted records and calculates the weights.

Download URLs use:
https://www150.statcan.gc.ca/n1/tbl/csv/TABLEID-eng.zip
Table IDs: 98100308, 98100264, 98100288, 98100317, 98100361, 98100341.
The original bulk downloads can be large; selected records are retained here.

REBUILD
Run python3 scripts/build.py from this folder to rebuild from the retained
source extracts. Python 3 and its standard library are sufficient to rebuild the data.
The stored national hierarchy template defines the parent-child structure.

VALIDATION
299 local hierarchy rows; 52 broad-scope summary rows; 13 locations.
112 sibling/final-sum checks including the Canada comparison all passed.
Rounded zero counts: Palestinian origin in Yukon; asylum claimants in
Northwest Territories. These are not proof of absence.
