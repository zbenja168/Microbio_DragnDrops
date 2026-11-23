BRICK = {
    "brick_num": 62,
    "brick_title": "Spectrum of Activity and Indications 1- β-lactams and Vancomycin",
    "games": [
        {
            "slug": "penicillin_subclasses",
            "title": "Penicillin Subclasses and Their Reach",
            "subtitle": "Match each penicillin subclass to its agents, coverage, and key limitation",
            "categories": ["Example agents", "Key coverage", "Limitation or note"],
            "data": {
                "Natural penicillins": {
                    "Example agents": "Penicillin V (VK) and penicillin G",
                    "Key coverage": "Susceptible Gram-positives, especially streptococci like S. pyogenes",
                    "Limitation or note": "Most S. aureus isolates resist them via penicillinase"
                },
                "Antistaphylococcal penicillins": {
                    "Example agents": "Nafcillin and oxacillin",
                    "Key coverage": "Methicillin-susceptible Staphylococcus aureus (MSSA)",
                    "Limitation or note": "Built to beat penicillinase, but MRSA stays resistant"
                },
                "Aminopenicillins": {
                    "Example agents": "Amoxicillin and ampicillin",
                    "Key coverage": "Streptococci, susceptible Enterococcus, and Listeria monocytogenes",
                    "Limitation or note": "IV ampicillin preferred for invasive Listeria infection"
                },
                "Antipseudomonal penicillin combination": {
                    "Example agents": "Piperacillin-tazobactam",
                    "Key coverage": "Gram-positives, Gram-negatives, anaerobes, and Pseudomonas aeruginosa",
                    "Limitation or note": "Tazobactam protects piperacillin from beta-lactamase degradation"
                }
            }
        },
        {
            "slug": "cephalosporin_generation_ladder",
            "title": "Cephalosporin Generation Ladder",
            "subtitle": "Match each generation to its agents, coverage shift, and high-yield point",
            "categories": ["Agents named", "Coverage shift", "High-yield point"],
            "data": {
                "First generation": {
                    "Agents named": "Cephalexin (PO) and cefazolin (IV)",
                    "Coverage shift": "Mainly Gram-positives; limited Gram-negative activity",
                    "High-yield point": "Skin infections and surgical prophylaxis; no MRSA"
                },
                "Second generation": {
                    "Agents named": "Cefuroxime, cefoxitin, and cefotetan",
                    "Coverage shift": "Somewhat less Gram-positive, more selected Gram-negative",
                    "High-yield point": "Gram-negative details deferred to later bricks"
                },
                "Third generation": {
                    "Agents named": "Ceftriaxone and ceftazidime",
                    "Coverage shift": "Gram-negative coverage extended beyond earlier generations",
                    "High-yield point": "Covers Neisseria meningitidis and Neisseria gonorrhoeae"
                },
                "Fourth generation": {
                    "Agents named": "Cefepime",
                    "Coverage shift": "Good Gram-positive plus more Gram-negative than third",
                    "High-yield point": "Still misses MRSA despite broad reach"
                },
                "Fifth generation": {
                    "Agents named": "Ceftaroline",
                    "Coverage shift": "MRSA activity plus selected Gram-negative organisms",
                    "High-yield point": "Does NOT cover Pseudomonas aeruginosa"
                }
            }
        },
        {
            "slug": "vanc_routes_and_topicals",
            "title": "Vancomycin Routes, Fidaxomicin, and Bacitracin",
            "subtitle": "Match each option to how it behaves in the body and what it is used for",
            "categories": ["Absorption or distribution", "Main use", "Key fact"],
            "data": {
                "Oral vancomycin": {
                    "Absorption or distribution": "Essentially unabsorbed; stays in the intestinal lumen",
                    "Main use": "Acceptable treatment for Clostridioides difficile infection",
                    "Key fact": "Acts as a topical therapy inside the colon"
                },
                "IV vancomycin": {
                    "Absorption or distribution": "Full systemic exposure but does not enter colon lumen",
                    "Main use": "Systemic Gram-positive infections including MRSA",
                    "Key fact": "Ineffective for C. difficile infection"
                },
                "Fidaxomicin": {
                    "Absorption or distribution": "Given by mouth for an intestinal infection",
                    "Main use": "Preferred for an initial nonfulminant adult CDI episode",
                    "Key fact": "Oral vancomycin is the acceptable alternative to it"
                },
                "Bacitracin": {
                    "Absorption or distribution": "Applied topically with low systemic toxicity risk",
                    "Main use": "Minor cuts, scrapes, and burns",
                    "Key fact": "Joins neomycin and polymyxin B in triple ointment"
                }
            }
        },
        {
            "slug": "infection_first_line_match",
            "title": "Infection to First-Line Agent",
            "subtitle": "Match each infection to its first-line agent and the organisms targeted",
            "categories": ["First-line agent", "Organisms targeted"],
            "data": {
                "Streptococcal pharyngitis": {
                    "First-line agent": "Oral penicillin such as penicillin VK",
                    "Organisms targeted": "Streptococcus pyogenes (group A Streptococcus)"
                },
                "Acute otitis media": {
                    "First-line agent": "Amoxicillin, with or without clavulanic acid",
                    "Organisms targeted": "Strep pneumoniae and susceptible Gram-negative bacteria"
                },
                "Uncomplicated skin and soft tissue infection": {
                    "First-line agent": "First-generation cephalosporin such as cephalexin",
                    "Organisms targeted": "Typically Gram-positive cocci"
                },
                "Surgical prophylaxis through the skin": {
                    "First-line agent": "Cefazolin given intravenously",
                    "Organisms targeted": "Skin Gram-positive cocci at the incision"
                },
                "MRSA infection": {
                    "First-line agent": "Vancomycin or ceftaroline",
                    "Organisms targeted": "Methicillin-resistant Staphylococcus aureus"
                },
                "Invasive Listeria infection": {
                    "First-line agent": "Intravenous ampicillin",
                    "Organisms targeted": "Listeria monocytogenes in meningitis or bacteremia"
                }
            }
        }
    ]
}
