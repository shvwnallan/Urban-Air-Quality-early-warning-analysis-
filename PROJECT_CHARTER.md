# Project Charter — Urban Air Quality Early-Warning Analysis



**Status:** Draft; stakeholder, thresholds, and other proposed choices need group/instructor confirmation.



## Decision and stakeholder



**Option:** DSA 2050 Option 02; “When and where do pollution levels pose higher exposure risk?”



**Stakeholder (proposed):** An air-quality/environmental-health planning team choosing where and when to prioritize monitoring or analyst review. No actual stakeholder is named in the brief or dataset; confirm with the group and, if possible, the stakeholder.



**Decision (proposed):** Which represented city-time periods merit follow-up because observed pollution is high or next-observation AQI is predicted high? Retrospective decision support only—not an operational alert or health instruction.



## Unit of analysis



One city-level air-quality observation at `air_datetime_utc`, with associated weather/location fields; use `geonameid` as preferred city key. The notebook derives a future-AQI target from the next observation. Confirm join key, timestamp alignment, and forecast interval from acquisition records.



## Research questions



**RQ1:** How do AQI/pollutants vary across represented cities and over time?



**RQ2:** How are weather conditions associated with pollutants and next-observation AQI? Association, not causation.



**RQ3:** On a chronological holdout, how does Random Forest compare with the simple baseline on macro-F1 and high-pollution precision, recall, and false-alarm rate?



**RQ4:** How could uneven coverage, sampling frequency, and missingness affect apparent hotspots and recommendations?



## Assumptions



The CSV names OpenWeather and GeoNames as sources; this is declared provenance, not verified acquisition evidence. Confirm endpoints, terms, GeoNames snapshot, and join procedure. Confirm row validity, units, duplicates, timestamps, and next-observation rule. AQI classes may differ by jurisdiction; observational weather relationships may be confounded. Selected cities are not representative of all neighbourhoods or residents; city measurements are not personal exposure.



## Success measure



Deliver a reproducible, leakage-aware chronological baseline/candidate comparison, reporting macro-F1 and high-pollution precision, recall, and false-alarm rate, then make a bounded recommendation that states uncertainty and coverage limits. Accuracy alone is insufficient. No operational recommendation without stakeholder-agreed recall and false-alarm thresholds; none are documented, so do not invent them or choose them after test results. Report negative results honestly.



## Scope



The supplied CSV has 128,323 observations and 88 columns, spans 24 Apr–29 Nov 2026, and includes 209 country codes, 597 GeoNames IDs, and 599 city-name strings; size is 84,810,447 bytes (about 80.9 MiB). The raw CSV is not in the repository. See [DATA_SOURCES.md](DATA_SOURCES.md).



**In scope:** Retrospective city-level air-quality/weather analysis, data-quality and coverage checks, descriptive comparisons, and documented next-observation model evaluation.



**Out of scope:** Live collection/alerts, personal exposure or health outcomes, causal claims, population-wide representativeness, and policy/medical advice. This is a research prototype, not a validated alert system.



## Ethical risks and safeguards



**Coverage bias:** Show missingness; limit claims to represented observations; do not treat unobserved places as low risk.



**False alarms/misses:** Report error and precision/recall trade-offs; do not publish model output as authoritative warning or health advice.



**Misinterpretation:** State AQI definition and forecast horizon; avoid causal language.



**Data rights/privacy:** Respect OpenWeather terms and GeoNames attribution; do not redistribute source CSV unless permitted or commit credentials. Check for identifying fields before sharing. DATA_SOURCES.md notes unresolved licensing details.



## Confirm before final submission



Confirm stakeholder/decision, join and forecast rules, source terms, and any operational thresholds. User reports four group members, while the brief says groups of three; confirm instructor approval and document it if required.

