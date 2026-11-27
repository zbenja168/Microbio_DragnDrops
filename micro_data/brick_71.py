BRICK = {
    "brick_num": 71,
    "brick_title": "Spectrum of Activity and Indications-3 Fluoroquinolones and Sulfonamides",
    "games": [
        {
            "slug": "fq_tmp_smx_spectrum",
            "title": "Fluoroquinolones vs TMP-SMX: Who Covers What",
            "subtitle": "Match each agent to its spectrum strength, Pseudomonas activity, and key clinical note",
            "categories": ["Spectrum strength", "Pseudomonas aeruginosa activity", "Key clinical note"],
            "data": {
                "Ciprofloxacin": {
                    "Spectrum strength": "Greatest activity against aerobic Gram-negative bacilli",
                    "Pseudomonas aeruginosa activity": "Yes, active against Pseudomonas aeruginosa",
                    "Key clinical note": "Limited coverage of S. pneumoniae and S. aureus"
                },
                "Levofloxacin": {
                    "Spectrum strength": "Gram-positive and Gram-negative; stronger on respiratory pathogens",
                    "Pseudomonas aeruginosa activity": "May be active against susceptible isolates",
                    "Key clinical note": "Respiratory fluoroquinolone that can also treat cystitis"
                },
                "Moxifloxacin": {
                    "Spectrum strength": "Enhanced Gram-positive activity, especially S. pneumoniae",
                    "Pseudomonas aeruginosa activity": "No reliable activity against Pseudomonas",
                    "Key clinical note": "Nonrenal elimination, so not used for UTIs"
                },
                "Sulfamethoxazole/trimethoprim": {
                    "Spectrum strength": "Some Gram-positives and Gram-negatives, incl. H. influenzae",
                    "Pseudomonas aeruginosa activity": "Not listed among its covered organisms",
                    "Key clinical note": "Covers many community-associated MRSA isolates"
                }
            }
        },
        {
            "slug": "fq_warnings",
            "title": "Fluoroquinolone Warnings (and an Imposter)",
            "subtitle": "Match each adverse effect or warning to its drug and the detail to remember",
            "categories": ["Drug or class responsible", "Detail to remember"],
            "data": {
                "QTc prolongation": {
                    "Drug or class responsible": "Fluoroquinolones",
                    "Detail to remember": "Avoid in patients at risk of a longer QT interval"
                },
                "Tendon rupture": {
                    "Drug or class responsible": "Fluoroquinolones (tendon toxicity)",
                    "Detail to remember": "Risk increases with age over 60"
                },
                "Use in pregnancy": {
                    "Drug or class responsible": "Fluoroquinolones (teratogenic)",
                    "Detail to remember": "Class should be avoided during pregnancy"
                },
                "Photosensitivity": {
                    "Drug or class responsible": "Fluoroquinolones (skin reaction to sunlight)",
                    "Detail to remember": "Exaggerated skin reaction after sun exposure"
                }
            }
        },
        {
            "slug": "sulfonamide_uses",
            "title": "Sulfonamides and Their Uses",
            "subtitle": "Match each sulfonamide to its form and its indication",
            "categories": ["Form or route", "Indication from the lecture"],
            "data": {
                "Sulfamethoxazole/trimethoprim": {
                    "Form or route": "Systemic combination agent",
                    "Indication from the lecture": "Common first-line therapy for acute cystitis"
                },
                "Sulfadiazine": {
                    "Form or route": "Systemic, given as part of combination therapy",
                    "Indication from the lecture": "Toxoplasmosis caused by Toxoplasma gondii"
                },
                "Silver sulfadiazine": {
                    "Form or route": "Topical preparation applied to skin",
                    "Indication from the lecture": "Burn wounds"
                },
                "Sulfacetamide": {
                    "Form or route": "Ophthalmic preparation",
                    "Indication from the lecture": "Selected eye infections"
                }
            }
        },
        {
            "slug": "coverage_table",
            "images": {"Pseudomonas": "pic_img/mipic-353.jpg"},
            "title": "Pathogen-Specific Coverage Table",
            "subtitle": "Match each pathogen group to its example organisms, regimen, and coverage",
            "categories": ["Example organisms", "Antibiotic regimen", "Coverage"],
            "data": {
                "Non-MRSA gram-positives": {
                    "Example organisms": "S. aureus, Group A Streptococcus, S. epidermidis",
                    "Antibiotic regimen": "Ampicillin/sulbactam or ertapenem",
                    "Coverage": "Good gram-positive coverage"
                },
                "MRSA": {
                    "Example organisms": "Methicillin-resistant Staphylococcus aureus",
                    "Antibiotic regimen": "Vancomycin or linezolid",
                    "Coverage": "MRSA coverage"
                },
                "Enteric gram-negatives (broad option)": {
                    "Example organisms": "E. coli, Klebsiella pneumoniae, Proteus mirabilis",
                    "Antibiotic regimen": "Ertapenem or levofloxacin/moxifloxacin",
                    "Coverage": "Good gram-positive and gram-negative coverage"
                },
                "Enteric gram-negatives (cephalosporin option)": {
                    "Example organisms": "Same enteric rods, Pseudomonas not included",
                    "Antibiotic regimen": "Ceftriaxone",
                    "Coverage": "Gram-negative coverage without Pseudomonas"
                },
                "Pseudomonas": {
                    "Example organisms": "Pseudomonas species",
                    "Antibiotic regimen": "Cefepime, piperacillin/tazobactam, carbapenems except ertapenem",
                    "Coverage": "Gram-negative and pseudomonal coverage"
                }
            }
        }
    ]
}
