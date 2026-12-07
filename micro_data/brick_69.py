BRICK = {
    "brick_num": 69,
    "brick_title": "Bacterial Tick-borne Diseases",
    "games": [
        {
            "slug": "tick_disease_matchup",
            "images": {"Lyme disease": "pic_img/msk-55-035.jpg", "Rocky Mountain spotted fever": "pic_img/fig-micro-69-08.jpg", "Ehrlichiosis": "pic_img/fig-micro-69-09.jpg"},
            "title": "Tick-Borne Disease Matchup",
            "subtitle": "Match each tick-borne condition to its cause, organism type, and hallmark clue",
            "categories": ["Cause", "Organism or trigger type", "Hallmark clue"],
            "data": {
                "Lyme disease": {
                    "Cause": "Borrelia burgdorferi",
                    "Organism or trigger type": "Spirochete with endoflagella; stains poorly by Gram",
                    "Hallmark clue": "Expanding bull's-eye rash (erythema migrans)"
                },
                "Rocky Mountain spotted fever": {
                    "Cause": "Rickettsia rickettsii",
                    "Organism or trigger type": "Gram-negative obligate intracellular coccobacillus",
                    "Hallmark clue": "Rash from wrists and ankles spreading to the trunk"
                },
                "Ehrlichiosis": {
                    "Cause": "E. chaffeensis, E. ewingii, or E. muris eauclairensis",
                    "Organism or trigger type": "Obligate intracellular bacteria in mononuclear phagocytes",
                    "Hallmark clue": "Mulberry-shaped morulae in monocytes"
                },
                "Alpha-gal syndrome": {
                    "Cause": "Allergy to galactose-alpha-1,3-galactose",
                    "Organism or trigger type": "Allergic reaction triggered by Lone star tick bites",
                    "Hallmark clue": "Allergic reaction after eating red meat"
                }
            }
        },
        {
            "slug": "tick_vectors",
            "images": {"Ixodes scapularis": "pic_img/fig-micro-69-01.jpg"},
            "title": "Know Your Ticks",
            "subtitle": "Match each tick to its common name, what it transmits, and a key fact",
            "categories": ["Common name", "Transmits", "Key fact"],
            "data": {
                "Ixodes scapularis": {
                    "Common name": "Blacklegged (deer) tick",
                    "Transmits": "Lyme disease and ehrlichiosis",
                    "Key fact": "Tiny nymphs go unnoticed; Lyme needs 36-48 h attachment"
                },
                "Dermacentor variabilis": {
                    "Common name": "American dog tick",
                    "Transmits": "Rocky Mountain spotted fever",
                    "Key fact": "Most common RMSF vector in the top five states"
                },
                "Dermacentor andersoni": {
                    "Common name": "Rocky Mountain wood tick",
                    "Transmits": "Rocky Mountain spotted fever, as a secondary vector",
                    "Key fact": "Same genus as the main RMSF vector"
                },
                "Amblyomma americanum": {
                    "Common name": "Lone star tick",
                    "Transmits": "Ehrlichiosis",
                    "Key fact": "Bites can cause red meat (alpha-gal) allergy"
                },
                "Rhipicephalus sanguineus": {
                    "Common name": "Brown dog tick",
                    "Transmits": "Rocky Mountain spotted fever, from a different genus",
                    "Key fact": "RMSF needs only 6-10 h of tick attachment"
                }
            }
        },
        {
            "slug": "lyme_stages",
            "title": "Stages of Lyme Disease",
            "subtitle": "Match each Lyme disease stage to its timing and hallmark features",
            "categories": ["Timing after bite", "Hallmark features"],
            "data": {
                "Stage 1: Early localized": {
                    "Timing after bite": "Days to a month",
                    "Hallmark features": "Single erythema migrans, fever, adenopathy, migratory aches"
                },
                "Stage 2: Early disseminated": {
                    "Timing after bite": "Weeks to months",
                    "Hallmark features": "Multiple rashes, meningitis, Bell palsy, AV heart block"
                },
                "Stage 3: Late disseminated": {
                    "Timing after bite": "Months to years",
                    "Hallmark features": "Asymmetric large-joint (knee) arthritis, memory loss, mood changes"
                },
                "Post-treatment Lyme disease syndrome": {
                    "Timing after bite": "Lingers after appropriate antibiotic therapy",
                    "Hallmark features": "Joint pain, fatigue, cognitive and sleep issues; possibly autoimmune"
                }
            }
        },
        {
            "slug": "tickborne_diagnostics",
            "title": "Diagnosing Tick-Borne Disease",
            "subtitle": "Match each lab test to the disease it targets and its key limitation",
            "categories": ["Disease targeted", "Key point or limitation"],
            "data": {
                "ELISA confirmed by second ELISA or Western blot": {
                    "Disease targeted": "Lyme disease",
                    "Key point or limitation": "Antibodies found in only 20-50% in the first 2 weeks"
                },
                "Paired IFA serology": {
                    "Disease targeted": "Rocky Mountain spotted fever (gold standard)",
                    "Key point or limitation": "Needs a fourfold IgG rise 2-4 weeks apart"
                },
                "Giemsa stain of rash biopsy": {
                    "Disease targeted": "Rocky Mountain spotted fever",
                    "Key point or limitation": "Organism rarely seen in blood until severe disease"
                },
                "Blood smear for morulae": {
                    "Disease targeted": "Ehrlichiosis",
                    "Key point or limitation": "Suggestive but not reliable enough to diagnose"
                },
                "Culture of rash or joint biopsy": {
                    "Disease targeted": "Lyme disease",
                    "Key point or limitation": "Slow (6-8 weeks) and labor-intensive"
                }
            }
        }
    ]
}
