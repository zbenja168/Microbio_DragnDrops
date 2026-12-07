BRICK = {
    "brick_num": 58,
    "brick_title": "Streptococci and Enterococci",
    "games": [
        {
            "slug": "strep_entero_lab_id",
            "images": {"S. pneumoniae": "pic_img/mipic-293.jpg"},
            "title": "Streptococci and Enterococci: Lab ID and Disease",
            "subtitle": "Match each organism to its hemolysis, key lab result, and classic infection",
            "categories": ["Hemolysis and appearance", "Key lab result", "Classic infection"],
            "data": {
                "S. pyogenes (group A)": {
                    "Hemolysis and appearance": "Beta-hemolytic chains, Lancefield group A",
                    "Key lab result": "Bacitracin sensitive; PYR positive (cherry red)",
                    "Classic infection": "Pharyngitis, impetigo, erysipelas, necrotizing fasciitis"
                },
                "S. agalactiae (group B)": {
                    "Hemolysis and appearance": "Beta-hemolytic chains, Lancefield group B",
                    "Key lab result": "Bacitracin resistant",
                    "Classic infection": "Neonatal bacteremia, meningitis, pneumonia, osteomyelitis"
                },
                "S. pneumoniae": {
                    "Hemolysis and appearance": "Alpha-hemolytic, lancet-shaped diplococci",
                    "Key lab result": "Optochin sensitive and bile soluble",
                    "Classic infection": "MOPSS: meningitis, otitis, pneumonia, sinusitis, sepsis"
                },
                "Viridans group streptococci": {
                    "Hemolysis and appearance": "Alpha-hemolytic chains without a capsule",
                    "Key lab result": "Optochin resistant and bile insoluble",
                    "Classic infection": "Dental caries; subacute endocarditis on damaged valves"
                },
                "S. gallolyticus (group D)": {
                    "Hemolysis and appearance": "Usually gamma-hemolytic; some strains alpha",
                    "Key lab result": "Grows in bile but not in 6.5% NaCl",
                    "Classic infection": "Subacute endocarditis flagging possible colon cancer"
                },
                "Enterococcus faecalis / faecium": {
                    "Hemolysis and appearance": "Gamma-hemolytic, mixed chains and diplococci",
                    "Key lab result": "Grows in 6.5% NaCl and bile; PYR positive",
                    "Classic infection": "Urinary, biliary and wound infections; nosocomial VRE"
                }
            }
        },
        {
            "slug": "gas_virulence_factors",
            "title": "S. pyogenes Virulence Factors",
            "subtitle": "Match each group A strep virulence factor to its mechanism and consequence",
            "categories": ["Mechanism", "Clinical consequence"],
            "data": {
                "Hyaluronidase": {
                    "Mechanism": "Breaks down connective tissue",
                    "Clinical consequence": "Facilitates tissue spread in cellulitis"
                },
                "M protein": {
                    "Mechanism": "Blocks complement, inhibiting opsonization and phagocytosis",
                    "Clinical consequence": "Molecular mimicry leading to rheumatic fever"
                },
                "Streptokinase": {
                    "Mechanism": "Converts plasminogen to plasmin (fibrinolysis)",
                    "Clinical consequence": "Plasmin-driven spread into adjacent tissues"
                },
                "Hyaluronic acid capsule": {
                    "Mechanism": "Antiphagocytic outer coat",
                    "Clinical consequence": "Lets the organism evade host phagocytes"
                },
                "SPE-A and SPE-C": {
                    "Mechanism": "Superantigens causing nonspecific T-cell activation",
                    "Clinical consequence": "Scarlet fever rash and toxic shock-like syndrome"
                }
            }
        },
        {
            "slug": "gas_tissue_and_toxin_disease",
            "images": {"Scarlet fever": "pic_img/fig-micro-11-06.jpg"},
            "title": "Group A Strep: Tissue and Toxin Diseases",
            "subtitle": "Match each S. pyogenes disease to its depth or source and hallmark finding",
            "categories": ["Depth or source", "Hallmark finding"],
            "data": {
                "Nonbullous impetigo": {
                    "Depth or source": "Epidermis at the site of inoculation",
                    "Hallmark finding": "Pustular, honey-crusted lesions"
                },
                "Erysipelas": {
                    "Depth or source": "Upper dermis and superficial lymphatics",
                    "Hallmark finding": "Raised, indurated, well-demarcated border"
                },
                "Cellulitis": {
                    "Depth or source": "Dermis and subcutaneous layer",
                    "Hallmark finding": "Red, warm, tender area with ill-defined borders"
                },
                "Necrotizing fasciitis": {
                    "Depth or source": "Deep fascia and subcutaneous tissues",
                    "Hallmark finding": "Pain out of proportion to exam; crepitus"
                },
                "Scarlet fever": {
                    "Depth or source": "Systemic erythrogenic toxin release with pharyngitis",
                    "Hallmark finding": "Sandpaper rash, strawberry tongue, circumoral pallor"
                },
                "Toxic shock-like syndrome": {
                    "Depth or source": "Systemic SPE-A release from a skin infection",
                    "Hallmark finding": "Hypotension, shock and multi-organ failure"
                }
            }
        },
        {
            "slug": "pneumococcus_factors_vaccines",
            "images": {"Polysaccharide capsule": "pic_img/mipic-249.jpg"},
            "title": "Pneumococcus: Virulence and Vaccines",
            "subtitle": "Match each S. pneumoniae factor or vaccine to what it is and why it matters",
            "categories": ["What it is or does", "Clinical relevance"],
            "data": {
                "Polysaccharide capsule": {
                    "What it is or does": "Reduces phagocytosis; marks smooth strains",
                    "Clinical relevance": "Needed for pneumonia, sepsis and meningitis"
                },
                "IgA protease": {
                    "What it is or does": "Cleaves IgA in mucosal secretions and blood",
                    "Clinical relevance": "Secondary factor that aids bacterial spread"
                },
                "Pneumolysin": {
                    "What it is or does": "Oxygen-labile toxin, stable without oxygen",
                    "Clinical relevance": "Beta-hemolysis anaerobically; rust-colored sputum"
                },
                "PCV15 / PCV20": {
                    "What it is or does": "Capsule polysaccharides conjugated to diphtheria toxin",
                    "Clinical relevance": "Given to children under 2 to elicit T-cell help"
                },
                "PPSV23": {
                    "What it is or does": "Polysaccharides of 23 types (over 90% of adult disease)",
                    "Clinical relevance": "All adults 65+ and at-risk people over age 2"
                }
            }
        }
    ]
}
