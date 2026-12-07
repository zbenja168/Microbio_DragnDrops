BRICK = {
    "brick_num": 57,
    "brick_title": "Staphylococci",
    "games": [
        {
            "slug": "staph_lab_tests",
            "images": {"Mannitol salt agar": "pic_img/fig-micro-06-05.jpg"},
            "title": "Staph Bench Tests: What Each One Tells You",
            "subtitle": "Match each lab test to what it detects, the species it singles out, and what a positive looks like",
            "categories": ["What it detects", "Species it singles out", "What a positive looks like"],
            "data": {
                "Catalase test": {
                    "What it detects": "Enzyme converting H2O2 to water and oxygen",
                    "Species it singles out": "All staph, versus Streptococcus and Enterococcus",
                    "What a positive looks like": "Bubbles of O2 when mixed with H2O2"
                },
                "Coagulase test": {
                    "What it detects": "Enzyme that promotes blood clot formation",
                    "Species it singles out": "S. aureus, the only positive staph",
                    "What a positive looks like": "Insoluble fibrin clot around the organism"
                },
                "Blood agar hemolysis": {
                    "What it detects": "Complete lysis of red blood cells",
                    "Species it singles out": "S. aureus (beta); the others are gamma",
                    "What a positive looks like": "Pale or clear zone around colonies"
                },
                "Mannitol salt agar": {
                    "What it detects": "Mannitol fermentation on 7.5% NaCl medium",
                    "Species it singles out": "S. aureus ferments; others give pink-red colonies",
                    "What a positive looks like": "Agar turns yellow"
                },
                "Novobiocin disk": {
                    "What it detects": "Susceptibility to the antibiotic novobiocin",
                    "Species it singles out": "S. saprophyticus, the only resistant one",
                    "What a positive looks like": "Growth right up to the disk (resistance)"
                },
                "Bile salt growth": {
                    "What it detects": "Ability to grow in the presence of bile salts",
                    "Species it singles out": "None: every staph is resistant",
                    "What a positive looks like": "Growth despite bile salts in the medium"
                }
            }
        },
        {
            "slug": "staph_infection_settings",
            "title": "Staph Infections: Which Species, Which Setting?",
            "subtitle": "Match each infection to its usual staph species, its setting, and a distinguishing clue",
            "categories": ["Usual species", "Typical setting or risk", "Distinguishing clue"],
            "data": {
                "Acute infective endocarditis": {
                    "Usual species": "S. aureus, attacking normal valves",
                    "Typical setting or risk": "Unsterile intravenous drug use",
                    "Distinguishing clue": "Rapid onset, large tricuspid vegetations"
                },
                "Early prosthetic valve endocarditis": {
                    "Usual species": "S. epidermidis, almost exclusively",
                    "Typical setting or risk": "First year after valve replacement surgery",
                    "Distinguishing clue": "Subacute course with few to no symptoms"
                },
                "Cystitis in a young woman": {
                    "Usual species": "S. saprophyticus, from vaginal and rectal flora",
                    "Typical setting or risk": "Sexual activity and a short urethra",
                    "Distinguishing clue": "Coagulase-negative isolate resistant to novobiocin"
                },
                "Catheter-associated UTI": {
                    "Usual species": "S. epidermidis on the indwelling device",
                    "Typical setting or risk": "Long-standing Foley catheter",
                    "Distinguishing clue": "Prevented by routine removal and replacement"
                },
                "Secondary staphylococcal pneumonia": {
                    "Usual species": "S. aureus, the post-viral invader",
                    "Typical setting or risk": "Recent influenza, COPD, cystic fibrosis or ventilator",
                    "Distinguishing clue": "1-10% of community but 20-50% of healthcare pneumonias"
                },
                "Staphylococcal food poisoning": {
                    "Usual species": "S. aureus strains making enterotoxin",
                    "Typical setting or risk": "Contaminated food, toxin already formed",
                    "Distinguishing clue": "Vomiting within 1-6 hours of eating"
                }
            }
        },
        {
            "slug": "aureus_toxins",
            "title": "S. aureus Toxins and the Diseases They Cause",
            "subtitle": "Match each toxin to its mechanism, its disease, and a hallmark clue",
            "categories": ["Mechanism", "Disease caused", "Hallmark clue"],
            "data": {
                "TSST-1": {
                    "Mechanism": "Superantigen linking MHC II to the CD4 T-cell receptor",
                    "Disease caused": "Toxic shock syndrome",
                    "Hallmark clue": "Tampon or nasal packing; palm-sole desquamation later"
                },
                "Enterotoxin": {
                    "Mechanism": "Heat-stable superantigen, survives 100 C for 1 hour",
                    "Disease caused": "Rapid-onset food poisoning",
                    "Hallmark clue": "Vomiting 1-6 hours after a contaminated meal"
                },
                "Exfoliatin": {
                    "Mechanism": "Protease that cleaves desmoglein-1 in desmosomes",
                    "Disease caused": "Bullous impetigo and scalded-skin syndrome",
                    "Hallmark clue": "Blister forms just below the stratum corneum"
                },
                "Panton-Valentine leukocidin": {
                    "Mechanism": "Phage-acquired pore-former that kills white cells",
                    "Disease caused": "Necrotizing pneumonia",
                    "Hallmark clue": "Healthy young person, flu-like illness to septic shock"
                }
            }
        },
        {
            "slug": "aureus_defenses_resistance",
            "images": {"Polysaccharide capsule": "pic_img/mipic-249.jpg"},
            "title": "Immune Evasion and Drug Resistance in S. aureus",
            "subtitle": "Match each factor to how it works and what it accomplishes",
            "categories": ["How it works", "What it accomplishes"],
            "data": {
                "Protein A": {
                    "How it works": "Binds the Fc region of IgG, flipping its orientation",
                    "What it accomplishes": "Blocks complement deposition and Fc-receptor phagocytosis"
                },
                "Polysaccharide capsule": {
                    "How it works": "Coats and hides the bacterial surface antigens",
                    "What it accomplishes": "Inhibits phagocytosis"
                },
                "Coagulase": {
                    "How it works": "Builds an insoluble fibrin capsule around the organism",
                    "What it accomplishes": "Shields the pathogen from the immune response"
                },
                "Penicillinase": {
                    "How it works": "Cleaves the beta-lactam ring of penicillin",
                    "What it accomplishes": "Makes most strains resistant to conventional penicillin"
                },
                "mecA gene": {
                    "How it works": "Encodes altered penicillin-binding proteins",
                    "What it accomplishes": "Methicillin and broad beta-lactam resistance (MRSA)"
                },
                "vanA gene": {
                    "How it works": "Alters the muramic acid side chain, sterically blocking binding",
                    "What it accomplishes": "Vancomycin resistance (VRSA), acquired from enterococci"
                }
            }
        }
    ]
}
