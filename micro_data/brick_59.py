BRICK = {
    "brick_num": 59,
    "brick_title": "Neisseria meningitidis and Haemophilus influenzae",
    "games": [
        {
            "slug": "organism_profiles",
            "images": {"Neisseria meningitidis": "pic_img/mipic-299.jpg", "Streptococcus pneumoniae": "pic_img/mipic-293.jpg"},
            "title": "Meningitis Bugs: Organism Profiles",
            "subtitle": "Match each organism to its Gram stain, capsule status, and classic disease",
            "categories": ["Gram stain and shape", "Capsule", "Classic disease"],
            "data": {
                "Neisseria meningitidis": {
                    "Gram stain and shape": "Gram-negative kidney bean-shaped diplococci",
                    "Capsule": "Polysaccharide capsule; serogroups A, B, C, X, Y, W-135",
                    "Classic disease": "Meningitis and meningococcemia in adolescents and young adults"
                },
                "Haemophilus influenzae type b (Hib)": {
                    "Gram stain and shape": "Gram-negative coccobacilli, nonmotile",
                    "Capsule": "Encapsulated serotype b, most common cause of fulminant disease",
                    "Classic disease": "Acute epiglottitis in unvaccinated children"
                },
                "Nonencapsulated H. influenzae": {
                    "Gram stain and shape": "Gram-negative coccobacilli (same as Hib)",
                    "Capsule": "No capsule; carrier rate up to 50-80%",
                    "Classic disease": "Otitis media, sinusitis, conjunctivitis"
                },
                "Streptococcus pneumoniae": {
                    "Gram stain and shape": "Gram-positive organism",
                    "Capsule": "Encapsulated (Please SHiNE my SKiS)",
                    "Classic disease": "Most common cause of acute bacterial meningitis in adults"
                }
            }
        },
        {
            "slug": "virulence_factors",
            "images": {"Polysaccharide capsule": "pic_img/mipic-249.jpg"},
            "title": "Virulence Factors of Neisseria and Haemophilus",
            "subtitle": "Match each virulence factor to what it is and how it drives disease",
            "categories": ["What it is", "Role in disease"],
            "data": {
                "Lipooligosaccharide (LOS)": {
                    "What it is": "LPS lacking the O antigen; acts as endotoxin",
                    "Role in disease": "Cytokine storm; toxic to ciliated respiratory cells in H. influenzae"
                },
                "Polysaccharide capsule": {
                    "What it is": "Surface antigen defining serogroups or serotypes",
                    "Role in disease": "Immune evasion; antiphagocytic; spleen clears these organisms"
                },
                "IgA protease": {
                    "What it is": "Enzyme that cleaves IgA",
                    "Role in disease": "Allows colonization of the nasopharynx"
                },
                "Pili and opacity proteins": {
                    "What it is": "Attachment factors of N. meningitidis",
                    "Role in disease": "Bind nasopharyngeal epithelium, endothelium, and erythrocytes"
                }
            }
        },
        {
            "slug": "clinical_syndromes",
            "images": {"Acute epiglottitis": "pic_img/repic-303.jpg", "Meningococcemia": "pic_img/fig-micro-55-08.jpg", "Acute otitis media": "pic_img/fig-micro-55-07.jpg"},
            "title": "Clinical Syndromes and Key Findings",
            "subtitle": "Match each syndrome to its usual cause and its hallmark finding",
            "categories": ["Usual cause", "Hallmark finding"],
            "data": {
                "Meningococcemia": {
                    "Usual cause": "N. meningitidis bloodstream infection",
                    "Hallmark finding": "High fever with hemorrhagic petechial rash; DIC"
                },
                "Waterhouse-Friderichsen syndrome": {
                    "Usual cause": "Complication of N. meningitidis septicemia",
                    "Hallmark finding": "Adrenal hemorrhage and necrosis causing adrenal failure"
                },
                "Acute epiglottitis": {
                    "Usual cause": "H. influenzae type b",
                    "Hallmark finding": "Drooling, dysphagia, cherry-red epiglottis, thumbprint sign on x-ray"
                },
                "Acute otitis media": {
                    "Usual cause": "Nonencapsulated H. influenzae, S. pneumoniae, M. catarrhalis",
                    "Hallmark finding": "Non-fulminant infection not prevented by the Hib vaccine"
                },
                "Hib cellulitis": {
                    "Usual cause": "H. influenzae type b in young children",
                    "Hallmark finding": "Tender reddish-blue facial swelling after URI or otitis"
                }
            }
        },
        {
            "slug": "vaccines_and_risk",
            "title": "Vaccines and Prevention",
            "subtitle": "Match each vaccine to its type, coverage, and schedule note",
            "categories": ["Vaccine type", "Coverage", "Schedule or note"],
            "data": {
                "MenACWY": {
                    "Vaccine type": "Quadrivalent conjugate vaccine",
                    "Coverage": "Serogroups A, C, W, Y but not B",
                    "Schedule or note": "Adolescents at 11-12 years with booster at 16"
                },
                "MenB": {
                    "Vaccine type": "Recombinant protein vaccine",
                    "Coverage": "Serogroup B only",
                    "Schedule or note": "Only for children 10 years and older"
                },
                "MenABCWY": {
                    "Vaccine type": "Pentavalent vaccine",
                    "Coverage": "All five serogroups A, B, C, W, Y",
                    "Schedule or note": "Single product covering B plus ACWY"
                },
                "Hib conjugate vaccine": {
                    "Vaccine type": "Capsular polysaccharide conjugated to tetanus toxoid",
                    "Coverage": "H. influenzae type b only",
                    "Schedule or note": "Starts at 2 months; cut invasive disease by 99%"
                }
            }
        }
    ]
}
