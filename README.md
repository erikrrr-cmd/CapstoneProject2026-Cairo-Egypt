# Cairo, Egypt | Spatial and semantic signatures

University of Vienna · Capstone Project 2026

How does an assigned perspective change the places a language model mentions in Cairo? How closely do these accounts resemble human descriptions? This repository contains the complete 17-configuration comparison. Start with the [source index](data/human/sources.csv), [model summary](results/summary/cosine_summary.csv) and [semantic results](results/semantic_signature).

## Study design

Five runs for each of 16 perspectives produced 1,360 descriptions. GPT-5.5 was tested without reasoning at temperatures 0, 0.5, 1 and 1.5 and with low, medium, high and xhigh reasoning. Claude Opus 4.8 used the same four reasoning labels. Gemini 3.5 Flash used minimal, low, medium and high. Mistral Large 3 used default settings. Late enrolment and licensing constraints prevented collection of Sonar Reasoning Pro. The configuration matrices therefore have 17 rows rather than the planned 18.

This edition presents all five runs per group. The earlier 150-word analysis retained 1,189 texts and left 20 groups empty. All 171 shorter responses came from Gemini low, medium and high. Some outputs may be incomplete. Compare [word counts](results/summary/word_counts.csv) before interpreting model differences. The complete sample is a sensitivity analysis relative to the earlier length filter.

## Data

- [AI texts](data/llm/descriptions/descriptions.csv) include labels, iteration, word count and JSON arrays of normalised places and harmonised entities. Join the feature tables using text_id. The coordinates table includes unmatched records and quality flags. Decimal degrees are used.
- [Human sources](data/human) comprise nine document units and six Reddit threads. Two units share a URL. Source features contain the extracted sets. The segment table indexes all 453 segments, totalling 46,332 words. Use comparison_unit to join source-level tables. Original human text is excluded because redistribution permissions were not established. The links identify the source pages. Pages may have changed.
- Human-only entity candidates are represented by stable, corpus-local identifiers to avoid publishing potentially identifying strings. Shared terms remain readable. The mapping is one-to-one across sources and preserves all set intersections. Place lists remain separate. See the [dictionary](data/DATA_DICTIONARY.csv).

## Results and interpretation

Each semantic chart has an adjacent CSV. SVGs use short labels. Read the corresponding matrix for full source and configuration IDs. Living 1 and 2 correspond to 1e3f3ei and 1wvb7vq. Travel 1 and 2 correspond to 1bypi0r and 1wzy1ju.

- [LLM comparisons](results/semantic_signature/llm) include 17 grouped Jaccard charts, 17 perspective cosine matrices and 16 configuration cosine matrices. Diagonal text cosine averages ten distinct pairs. Off-diagonal cells average 25 pairs. Jaccard bars average defined pairs only. NA indicates no defined pair. Seven entity means are undefined.
- [AI vs human](results/semantic_signature/llm_human) contains 16 cosine and 32 Jaccard matrices. Each cell averages five repetitions. Mean cosine is 0.6454. Mean place and entity Jaccard are 0.0283 and 0.0230. Jaccard colours use a square-root scale. Numbers are untransformed.
- [Human Jaccard](results/semantic_signature/human) and [human cosine](results/semantic_signature/human_human) compare 15 sources. Exclude self-comparisons when summarising the 105 unique pairs.
- [Spatial results](results/spatial_signature) contain 205 main AI maps, 29 additional sensitivity maps, a pooled human comparison and summary tables. The maps use accepted coordinates with separate broader sensitivity matches. Only 11 human sources contribute 151 geocoded mentions at 20 positions. Wikipedia and Wikivoyage supply 117 mentions. The pooled human overview uses a 3 km bandwidth. The AI–human spatial comparisons use Gaussian kernels at 500, 750 and 1,000 m on a 250 m grid. AI place counts are per unique place per description. Sparse groups lack eligible maps. See the summary for weighting and bandwidth checks.

## Methods and checks

AI place recognition used GLiNER medium v2.5 at threshold 0.4. The place comparison uses the archived normalised GLiNER sets. Both corpora were processed with spaCy 3.8.18 and en_core_web_sm 3.8.0 for entities, a deviation from the proposed GPT extraction. The retained labels were PERSON, ORG, NORP, EVENT, WORK_OF_ART, PRODUCT, LANGUAGE and LAW. Rules normalised spelling and removed generic terms, interface fragments and geographic candidates. Ambiguous terms were held out. The cultural category includes nationalities, languages and religious identities. This comparison is exploratory. Removing Egyptian and Cairene reduced mean entity overlap to 0.00792. The original, differently extracted baseline appears only in the [sensitivity table](results/summary/sensitivity.csv).

A union of two empty sets is undefined. With one empty set the score is zero. Of 1,360 AI descriptions, 214 have empty entity sets and six have empty place sets. Text embeddings used all-mpnet-base-v2, non-overlapping 300-token AI chunks, token-weighted pooling and L2 normalisation. All 20,400 AI–human cosine scores were verified from stored vectors by ID. The original human encoding was not independently reconstructed. Interface markers occurred in 126 of 156 Reddit segments and may affect the stored vectors.

To verify the published Jaccard results, run the following from the repository root with Python 3.11 or later.

```bash
python -m pip install -r requirements.txt
python code/check_results.py
```

The check reconstructs the Jaccard tables from the released sets. Regenerating text, embeddings, initial extraction and maps requires further local resources. The course prompt is included. No API credentials are required for verification. AI assistance supported coding, checks, visualisation and drafting. Third-party sources retain their respective usage conditions.
