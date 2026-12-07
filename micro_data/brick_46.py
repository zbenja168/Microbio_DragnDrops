BRICK = {
    "brick_num": 46,
    "brick_title": "Antifungals — Drugs to Treat Fungal Infections",
    "games": [
        {
            "slug": "target_and_mechanism",
            "title": "Antifungal Targets and Mechanisms",
            "subtitle": "Match each antifungal drug to its fungal target and mechanism of action",
            "categories": ["Fungal Target", "Mechanism of Action"],
            "data": {
                "Amphotericin B": {
                    "Fungal Target": "Ergosterol in the fungal cell membrane",
                    "Mechanism of Action": "Binds ergosterol, forming pores that leak cell contents; fungicidal"
                },
                "Fluconazole": {
                    "Fungal Target": "14-alpha-sterol demethylase, a fungal CYP450",
                    "Mechanism of Action": "Blocks conversion of lanosterol to ergosterol; fungistatic"
                },
                "Caspofungin": {
                    "Fungal Target": "Beta-glucan of the fungal cell wall",
                    "Mechanism of Action": "Large lipopeptide that inhibits beta-glucan synthesis, disrupting the cell wall"
                },
                "Flucytosine": {
                    "Fungal Target": "Fungal DNA and RNA synthesis",
                    "Mechanism of Action": "Converted to fluorouracil, which competes with uracil; fungistatic"
                },
                "Griseofulvin": {
                    "Fungal Target": "Microtubules in keratin-rich tissues",
                    "Mechanism of Action": "Interferes with microtubule function, inhibiting mitosis; fungistatic"
                },
                "Terbinafine": {
                    "Fungal Target": "The fungal enzyme squalene epoxidase",
                    "Mechanism of Action": "Blocks ergosterol synthesis, forming squalene epoxide from squalene; fungicidal"
                }
            }
        },
        {
            "slug": "spectrum_bug_drug",
            "images": {"Cryptococcus neoformans": "pic_img/mipic-080.jpg", "Dermatophyte nail bed infection": "pic_img/fig-micro-47-13.jpg", "Aspergillus infection": "pic_img/fig-micro-44-15.jpg"},
            "title": "Spectrum of Activity: Bug Meets Drug",
            "subtitle": "Match each fungal infection to its antifungal of choice and that drug's class",
            "categories": ["First-Line Antifungal", "Drug Class"],
            "data": {
                "Oral thrush and vaginal candidiasis": {
                    "First-Line Antifungal": "Nystatin as creams, oral suspensions, and suppositories",
                    "Drug Class": "Polyene too toxic for parenteral use"
                },
                "Systemic candidiasis": {
                    "First-Line Antifungal": "Fluconazole, which covers systemic Candida infections",
                    "Drug Class": "Azole eliminated renally, not hepatically"
                },
                "Candida krusei and glabrata": {
                    "First-Line Antifungal": "An echinocandin such as caspofungin",
                    "Drug Class": "Echinocandin, available only as IV"
                },
                "Dermatophyte nail bed infection": {
                    "First-Line Antifungal": "Topical terbinafine; an azole is the alternative",
                    "Drug Class": "Squalene epoxidase inhibitor for keratin-rich tissue"
                },
                "Aspergillus infection": {
                    "First-Line Antifungal": "Voriconazole, reliably absorbed by the oral route",
                    "Drug Class": "Azole with strong CYP3A4 inhibition"
                },
                "Cryptococcus neoformans": {
                    "First-Line Antifungal": "Amphotericin B, with or without flucytosine",
                    "Drug Class": "Polyene given IV for systemic disease"
                }
            }
        },
        {
            "slug": "adverse_reactions",
            "title": "Antifungal Adverse Drug Reactions",
            "subtitle": "Match each antifungal to its hallmark toxicity and the other reactions to watch for",
            "categories": ["Hallmark Toxicity", "Also Watch For"],
            "data": {
                "Amphotericin B": {
                    "Hallmark Toxicity": "Nephrotoxicity with potassium and magnesium wasting",
                    "Also Watch For": "Anemia from reduced kidney EPO; seizures with intrathecal use"
                },
                "Azoles (as a class)": {
                    "Hallmark Toxicity": "QT prolongation, an ECG change linked to arrhythmia",
                    "Also Watch For": "Class-wide effect on liver function tests"
                },
                "Flucytosine": {
                    "Hallmark Toxicity": "Dose-dependent myelosuppression: anemia, neutropenia, thrombocytopenia",
                    "Also Watch For": "Hepatotoxicity with increased bilirubin; hypoglycemia"
                },
                "Griseofulvin": {
                    "Hallmark Toxicity": "Contraindicated in pregnancy and severe liver disease",
                    "Also Watch For": "Photosensitivity that limits its use"
                },
                "Terbinafine": {
                    "Hallmark Toxicity": "GI upset, rash, headache, and taste disturbances",
                    "Also Watch For": "Hepatotoxicity can occur with its use"
                },
                "Nystatin": {
                    "Hallmark Toxicity": "Nausea, vomiting, and diarrhea are common",
                    "Also Watch For": "Electrolyte changes in magnesium and potassium"
                }
            }
        },
        {
            "slug": "pk_and_interactions",
            "title": "Pharmacokinetics and Drug Interactions",
            "subtitle": "Match each antifungal to its route and distribution and its elimination or key interaction",
            "categories": ["Route and Distribution", "Elimination or Key Interaction"],
            "data": {
                "Amphotericin B": {
                    "Route and Distribution": "IV colloidal, lipid complex, or liposomal; reaches all tissues except CNS",
                    "Elimination or Key Interaction": "Slow hepatic metabolism; small fraction excreted in urine"
                },
                "Fluconazole": {
                    "Route and Distribution": "Reliably absorbed orally, but CNS drug level is very low",
                    "Elimination or Key Interaction": "Renally eliminated; CYP2C9 inhibition raises levels of warfarin"
                },
                "Ketoconazole": {
                    "Route and Distribution": "Oral absorption is variable since gastric acidity is required",
                    "Elimination or Key Interaction": "Inhibits mammalian CYP450, causing gynecomastia and decreased libido"
                },
                "Caspofungin": {
                    "Route and Distribution": "Available only as an IV formulation, like all echinocandins",
                    "Elimination or Key Interaction": "Half-life of 11-48 hours; loading dose in most regimens"
                },
                "Flucytosine": {
                    "Route and Distribution": "Effective orally; distributed to most tissues including the CNS",
                    "Elimination or Key Interaction": "Eliminated intact in urine; reduce dose in renal impairment"
                },
                "Griseofulvin": {
                    "Route and Distribution": "Oral formulation acting in keratin-rich skin, nails, and hair",
                    "Elimination or Key Interaction": "CYP inducer; can cause hormonal contraceptive failure"
                }
            }
        }
    ]
}
