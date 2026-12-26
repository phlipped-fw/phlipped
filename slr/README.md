# Systematic literature review data

Data behind chapter 2 of the PHLIPPED report (Kitchenham and Charters, 2007; PRISMA 2020). File and column names are in Portuguese, the language the review was run in. Ids: `R###` database records, `S###` snowballing records.

| Path | What it holds |
|---|---|
| `protocolo_RSL__2026-11-23.md` | protocol v0.1, draft of 23/11/2026, before the search |
| `protocolo_RSL.md` | protocol v0.2 of 24/11/2026, the version the search ran on (adds amendment A1), with every later change logged in section 11 |
| `piloto/` | OpenAlex calibration pilot (not part of the official search) |
| `conducao/registos_unicos.csv` | 420 unique records after deduplication |
| `conducao/lote*.csv`, `conducao/decisoes_lote*.csv` | stages 1 and 2, decision and criterion per record |
| `conducao/amostra10_cega.csv`, `conducao/amostra10_revisor2.csv`, `concordancia_crivo2.md` | 10 % agreement sample (seed 20261124) and kappa |
| `conducao/c3*`, `extracao.csv` | stage 3 on full text: decision, quality Q1 to Q5, extraction form |
| `snowball/` | backward and forward snowballing on OpenAlex: candidates, decisions, extraction (`sb3_extracao.csv`), the 104 texts not screened (`PDFS_A_OBTER_snowball.md`, DV9) |
| `quadro_contagem.md` | counts per stage (PRISMA flow) |
| `referencias_estudos.md` | full references of the included studies |
| `sintese/` | scripts that generate the chapter 2 tables (`python3 tabelas.py` inside `sintese/`) |

The snowballing figures of 2,039 records identified and 1,245 removed before screening come from the OpenAlex export, which is withheld; `snowball/snowball.py` regenerates it from the OpenAlex API. Every count from 794 onwards can be recomputed from the files here.

Left out on purpose: full texts and text extracts (publisher copyright), raw database API exports and the abstract column of every CSV (publisher terms), and working notes. Titles, DOIs and decisions are enough to trace every count in the report.
