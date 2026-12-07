BRICK = {
    "brick_num": 66,
    "brick_title": "Salmonella, Shigella, and Campylobacter spp.",
    "games": [
        {
            "slug": "bloody_diarrhea_comparison",
            "images": {"Campylobacter jejuni": "pic_img/mipic-333.jpg"},
            "title": "Bloody Diarrhea Bugs Side by Side",
            "subtitle": "Match each pathogen to its reservoir, dose or incubation, and signature complication",
            "categories": ["Reservoir", "Dose or incubation clue", "Signature complication"],
            "data": {
                "Nontyphoidal Salmonella": {
                    "Reservoir": "Poultry, eggs, meats, reptiles, amphibians, livestock, pets",
                    "Dose or incubation clue": "Large dose needed; symptoms 8-72 hours after ingestion",
                    "Signature complication": "Disseminated disease such as osteomyelitis in sickle cell"
                },
                "Typhoidal Salmonella (S. Typhi, S. Paratyphi)": {
                    "Reservoir": "Humans only; no animal reservoir",
                    "Dose or incubation clue": "Incubation 6-30 days (typhoid) or 1-10 days (paratyphoid)",
                    "Signature complication": "Chronic carriage in 1-5%, shedding for years"
                },
                "Shigella spp.": {
                    "Reservoir": "Humans and primates only",
                    "Dose or incubation clue": "Only 10-100 bacteria needed; symptoms in 1-3 days",
                    "Signature complication": "Toxic megacolon, rectal prolapse, or HUS (S. dysenteriae type I)"
                },
                "Campylobacter jejuni": {
                    "Reservoir": "Gut of poultry, cattle, swine, wild birds, dogs, cats",
                    "Dose or incubation clue": "Incubation 2-5 days; symptoms last 1-7 days",
                    "Signature complication": "Guillain-Barre syndrome in about 1 per 1,000 infections"
                }
            }
        },
        {
            "slug": "lab_id_tests",
            "images": {"TSI agar": "pic_img/fig-micro-56-14.jpg", "MacConkey or EMB agar": "pic_img/fig-micro-56-16.jpg"},
            "title": "Lab Clues That Split the Trio",
            "subtitle": "Match each lab test or observation to what it shows and which organism it singles out",
            "categories": ["What it shows", "How it separates the organisms"],
            "data": {
                "TSI agar": {
                    "What it shows": "Yellow butt from glucose fermentation, black precipitate from H2S",
                    "How it separates the organisms": "Salmonella makes H2S; Shigella shows no black precipitate"
                },
                "Oxidase test": {
                    "What it shows": "Whether the organism produces oxidase",
                    "How it separates the organisms": "Campylobacter positive; Salmonella and Shigella negative"
                },
                "MacConkey or EMB agar": {
                    "What it shows": "Lactose fermentation by colonies",
                    "How it separates the organisms": "Salmonella and Shigella are non-lactose fermenters"
                },
                "Incubation at 42 C": {
                    "What it shows": "Optimal growth above the usual 37 C",
                    "How it separates the organisms": "Campylobacter grows best at this temperature"
                },
                "Gram stain morphology": {
                    "What it shows": "Curved or S-shaped versus straight gram-negative rods",
                    "How it separates the organisms": "Campylobacter is curved; the other two are straight"
                },
                "Motility": {
                    "What it shows": "Flagella-driven movement",
                    "How it separates the organisms": "Salmonella is motile; Shigella is non-motile"
                }
            }
        },
        {
            "slug": "virulence_factors",
            "title": "Virulence Factors and What They Do",
            "subtitle": "Match each virulence factor to its organism and mechanism",
            "categories": ["Organism", "Mechanism"],
            "data": {
                "Type III secretion system": {
                    "Organism": "Salmonella, Shigella and Campylobacter",
                    "Mechanism": "Needle injects effector proteins to drive entry and survival"
                },
                "Host actin polymerization": {
                    "Organism": "Shigella spp.",
                    "Mechanism": "Rocket-like propulsion of a non-motile bug into flanking cells"
                },
                "Shiga toxin": {
                    "Organism": "Shigella dysenteriae type I (shared with EHEC)",
                    "Mechanism": "AB toxin inactivating 28S rRNA of the 60S subunit"
                },
                "Cytolethal distending toxin": {
                    "Organism": "Campylobacter spp.",
                    "Mechanism": "Double-stranded DNA breaks causing cell cycle arrest and death"
                },
                "Vi capsular antigen": {
                    "Organism": "Typhoidal Salmonella serotypes",
                    "Mechanism": "Polysaccharide capsule; target of the inactivated typhoid vaccine"
                },
                "Peptidoglycan and LPS": {
                    "Organism": "Shigella spp. (LPS in all three)",
                    "Mechanism": "Bind pattern recognition receptors and induce inflammation"
                }
            }
        },
        {
            "slug": "complications",
            "title": "Complications After Enteric Infection",
            "subtitle": "Match each complication to its linked organism, key feature, and risk or mechanism",
            "categories": ["Linked organism(s)", "Key feature", "Risk factor or mechanism"],
            "data": {
                "Reactive arthritis": {
                    "Linked organism(s)": "Enteric pathogens plus Chlamydia trachomatis and N. gonorrhoeae",
                    "Key feature": "Conjunctivitis, urethritis and arthritis 1-4 weeks later",
                    "Risk factor or mechanism": "70-90% of patients carry HLA-B27"
                },
                "Guillain-Barre syndrome": {
                    "Linked organism(s)": "Campylobacter, the most common US cause",
                    "Key feature": "Ascending numbness, tingling and leg weakness",
                    "Risk factor or mechanism": "Molecular mimicry with peripheral nerve components"
                },
                "Hemolytic uremic syndrome": {
                    "Linked organism(s)": "Shigella dysenteriae type I",
                    "Key feature": "Acute kidney injury, hemolytic anemia, thrombocytopenia",
                    "Risk factor or mechanism": "Toxin damages endothelium, forming platelet-rich microthrombi"
                },
                "Disseminated salmonellosis": {
                    "Linked organism(s)": "Nontyphoidal Salmonella",
                    "Key feature": "Septicemia, osteomyelitis, septic arthritis, meningitis",
                    "Risk factor or mechanism": "Functional asplenia in sickle cell disease"
                },
                "Toxic megacolon": {
                    "Linked organism(s)": "Shigella spp.",
                    "Key feature": "Colonic enlargement with risk of perforation",
                    "Risk factor or mechanism": "Elderly, immunocompromised and children at risk"
                }
            }
        }
    ]
}
