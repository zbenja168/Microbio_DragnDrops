BRICK = {
    "brick_num": 70,
    "brick_title": "Spectrum of Activity and indications-2 β-lactams and 30s Inhibitors",
    "games": [
        {
            "slug": "beta_lactam_gram_negative",
            "title": "β-Lactams: Gram-Negative Reach",
            "subtitle": "Match each β-lactam to its gram-negative coverage, key gap, and typical use",
            "categories": ["Gram-negative coverage", "Key gap", "Typical use"],
            "data": {
                "Amoxicillin / ampicillin": {
                    "Gram-negative coverage": "Selected organisms remembered as HENPEK",
                    "Key gap": "No reliable Pseudomonas or ESBL coverage",
                    "Typical use": "With clavulanate for acute bacterial sinusitis"
                },
                "Piperacillin-tazobactam": {
                    "Gram-negative coverage": "Broad, including susceptible Pseudomonas aeruginosa",
                    "Key gap": "Not reliably active against ESBL producers",
                    "Typical use": "Initial empiric therapy for polymicrobial infection"
                },
                "Meropenem": {
                    "Gram-negative coverage": "Most gram-negatives, including ESBL producers",
                    "Key gap": "Gram-positive coverage excludes MRSA",
                    "Typical use": "Most reliable treatment for ESBL-producing bacteria"
                },
                "Ertapenem": {
                    "Gram-negative coverage": "Most gram-negatives like other carbapenems",
                    "Key gap": "Misses Pseudomonas, Enterococcus, Acinetobacter (PEA)",
                    "Typical use": "Carbapenem option when PEA organisms are not suspected"
                },
                "Aztreonam": {
                    "Gram-negative coverage": "Aerobic gram-negative bacilli, including Pseudomonas",
                    "Key gap": "No gram-positive or anaerobic activity",
                    "Typical use": "Gram-negative infection while sparing the microbiota"
                }
            }
        },
        {
            "slug": "bug_drug_coverage",
            "images": {"Pseudomonas aeruginosa": "pic_img/mipic-353.jpg", "Rickettsia species": "pic_img/mipic-370.jpg", "Enterococcus species": "pic_img/fig-micro-11-04.jpg"},
            "title": "Covers It vs Misses It",
            "subtitle": "For each organism group, match an agent that covers it and one that does not",
            "categories": ["An agent that covers it", "An agent that misses it"],
            "data": {
                "ESBL-producing Enterobacterales": {
                    "An agent that covers it": "Meropenem (a carbapenem)",
                    "An agent that misses it": "Piperacillin-tazobactam"
                },
                "Pseudomonas aeruginosa": {
                    "An agent that covers it": "Aztreonam",
                    "An agent that misses it": "Amoxicillin-clavulanate"
                },
                "MRSA": {
                    "An agent that covers it": "Vancomycin or doxycycline",
                    "An agent that misses it": "Carbapenems such as imipenem"
                },
                "Enterococcus species": {
                    "An agent that covers it": "Ampicillin or amoxicillin",
                    "An agent that misses it": "Ertapenem"
                },
                "Anaerobic bacteria": {
                    "An agent that covers it": "Piperacillin-tazobactam",
                    "An agent that misses it": "Aztreonam or aminoglycosides"
                },
                "Rickettsia species": {
                    "An agent that covers it": "Doxycycline (first-line)",
                    "An agent that misses it": "Gentamicin"
                }
            }
        },
        {
            "slug": "aminoglycoside_pharmacology",
            "title": "Aminoglycoside Pharmacology",
            "subtitle": "Match each aminoglycoside property to what it means and its consequence",
            "categories": ["What the lecture says", "Clinical consequence"],
            "data": {
                "Oral absorption": {
                    "What the lecture says": "Poorly absorbed from the gut",
                    "Clinical consequence": "Systemic infections need parenteral dosing"
                },
                "Elimination": {
                    "What the lecture says": "Primarily renally eliminated",
                    "Clinical consequence": "Kidney function governs drug clearance"
                },
                "Killing pattern": {
                    "What the lecture says": "Concentration-dependent killing (Cmax:MIC)",
                    "Clinical consequence": "Higher peaks produce greater antibacterial activity"
                },
                "Post-antibiotic effect": {
                    "What the lecture says": "Growth stays suppressed after levels fall below MIC",
                    "Clinical consequence": "Killing persists after the drug is stopped or reduced"
                },
                "Uptake into bacteria": {
                    "What the lecture says": "Requires oxygen-dependent transport",
                    "Clinical consequence": "Ineffective against anaerobic organisms"
                }
            }
        },
        {
            "slug": "clinical_picks",
            "title": "Infection to Empiric Pick",
            "subtitle": "Match each clinical scenario to its likely pathogens and the regimen the lecture names",
            "categories": ["Likely pathogens", "Regimen"],
            "data": {
                "Acute bacterial sinusitis": {
                    "Likely pathogens": "S. pneumoniae, H. influenzae, M. catarrhalis",
                    "Regimen": "Amoxicillin/clavulanate"
                },
                "Nonpurulent cellulitis, stable outpatient": {
                    "Likely pathogens": "β-hemolytic streptococci, especially S. pyogenes",
                    "Regimen": "Oral cephalexin plus elevation and analgesia"
                },
                "Bacterial meningitis, adult": {
                    "Likely pathogens": "S. pneumoniae, N. meningitidis, H. influenzae",
                    "Regimen": "Ceftriaxone with or without vancomycin"
                },
                "Bacterial meningitis, over 50": {
                    "Likely pathogens": "The usual three plus Listeria monocytogenes",
                    "Regimen": "Ampicillin plus ceftriaxone and vancomycin"
                },
                "Tick-borne rickettsial infection": {
                    "Likely pathogens": "Rickettsia species",
                    "Regimen": "Doxycycline as first-line therapy"
                }
            }
        }
    ]
}
