BRICK = {
    "brick_num": 68,
    "brick_title": "Atypical Bacteria",
    "games": [
        {
            "slug": "atypicals_summary",
            "images": {"Mycoplasma pneumoniae": "pic_img/mipic-359.jpg", "Legionella pneumophila": "pic_img/fig-micro-27-15.jpg"},
            "title": "The Four Atypicals at a Glance",
            "subtitle": "Match each atypical bacterium to its structure, transmission, and lab ID",
            "categories": ["Structure and morphology", "Transmission", "Lab identification"],
            "data": {
                "Mycoplasma pneumoniae": {
                    "Structure and morphology": "Tiny, pleomorphic, no cell wall; sterols in membrane",
                    "Transmission": "Person-to-person via respiratory droplets",
                    "Lab identification": "PCR preferred; culture on sterol-containing Eaton agar"
                },
                "Chlamydia pneumoniae": {
                    "Structure and morphology": "Tiny, obligate intracellular; outer membrane but no Gram stain",
                    "Transmission": "Respiratory droplets, contact, rarely contaminated surfaces",
                    "Lab identification": "PCR preferred; iodine or immunofluorescent stain of inclusions"
                },
                "Chlamydia psittaci": {
                    "Structure and morphology": "Obligate intracellular, relies on host cell ATP",
                    "Transmission": "Zoonotic: contact with infected parrots, cockatoos, macaws",
                    "Lab identification": "Nucleic acid amplification; inclusions need cell culture to grow"
                },
                "Legionella pneumophila": {
                    "Structure and morphology": "Aerobic gram-negative rod that stains poorly by Gram stain",
                    "Transmission": "Environmental water aerosols; never person-to-person",
                    "Lab identification": "Urine serotype 1 antigen, silver stain, BCYE agar culture"
                }
            }
        },
        {
            "slug": "atypical_syndromes",
            "images": {"Mycoplasma pneumonia": "pic_img/fig-micro-27-02.jpg"},
            "title": "Atypical Syndromes Compared",
            "subtitle": "Match each illness to its typical host, clinical hallmark, and course",
            "categories": ["Typical host or setting", "Clinical hallmark", "Course or severity"],
            "data": {
                "Mycoplasma pneumonia": {
                    "Typical host or setting": "Children and young adults in dorms, barracks, daycares",
                    "Clinical hallmark": "Streaky interstitial infiltrates worse than symptoms suggest",
                    "Course or severity": "Walking pneumonia; cough may last over a month"
                },
                "C. pneumoniae infection": {
                    "Typical host or setting": "Young people in dorms, daycares, military bases, prisons",
                    "Clinical hallmark": "Starts with pharyngitis, rhinitis, sinusitis, or otitis media",
                    "Course or severity": "Symptoms last 1-2 weeks; recovery usually without treatment"
                },
                "Psittacosis": {
                    "Typical host or setting": "Bird owners and people who work around birds",
                    "Clinical hallmark": "Flu-like illness to severe pneumonia with high fever",
                    "Course or severity": "Rarely hepatitis, myocarditis, encephalitis; can be lethal"
                },
                "Legionnaires' disease": {
                    "Typical host or setting": "Adults over 40, elderly or immunocompromised",
                    "Clinical hallmark": "High fever, watery diarrhea, hyponatremia, lobar pattern",
                    "Course or severity": "Most lethal atypical; can progress as fast as typical pneumonia"
                },
                "Pontiac fever": {
                    "Typical host or setting": "Recognized mainly during Legionnaires' outbreaks",
                    "Clinical hallmark": "Flu-like illness often dismissed as influenza",
                    "Course or severity": "Self-limiting, resolves in 3-6 days without intervention"
                }
            }
        },
        {
            "slug": "atypical_lab_tools",
            "images": {"Buffered charcoal yeast extract agar": "pic_img/fig-micro-27-14.jpg"},
            "title": "Atypical Lab Toolkit",
            "subtitle": "Match each lab method to its organism and what it shows or requires",
            "categories": ["Organism", "What it shows or requires"],
            "data": {
                "Eaton agar": {
                    "Organism": "Mycoplasma pneumoniae",
                    "What it shows or requires": "Sterol-supplemented medium; fried-egg colonies after weeks"
                },
                "Buffered charcoal yeast extract agar": {
                    "Organism": "Legionella pneumophila",
                    "What it shows or requires": "Supplies the iron and cysteine this fastidious rod needs"
                },
                "Urine antigen immunoassay": {
                    "Organism": "Legionella pneumophila serotype 1",
                    "What it shows or requires": "Rapid field test covering about 90% of Legionnaires' cases"
                },
                "Cold agglutination test": {
                    "Organism": "Mycoplasma pneumoniae (historical)",
                    "What it shows or requires": "Chilled serum antibodies clump RBCs; nonspecific, now abandoned"
                },
                "Iodine or Giemsa stain": {
                    "Organism": "Chlamydia species",
                    "What it shows or requires": "Highlights large inclusion bodies filling the host cell"
                },
                "Silver stain": {
                    "Organism": "Legionella in a produced sputum sample",
                    "What it shows or requires": "Visualizes a rod that the Gram stain shows poorly"
                }
            }
        },
        {
            "slug": "atypical_virulence",
            "images": {"Coiling phagocytosis": "pic_img/fig-micro-27-13.jpg"},
            "title": "Life Cycles and Virulence Tricks",
            "subtitle": "Match each structure or process to its organism and role in disease",
            "categories": ["Organism", "Role in disease"],
            "data": {
                "Elementary body": {
                    "Organism": "Chlamydia species",
                    "Role in disease": "Tough, spore-like infectious form that attaches and enters cells"
                },
                "Reticulate body": {
                    "Organism": "Chlamydia species (inside the inclusion)",
                    "Role in disease": "Non-infectious, metabolically active form dividing by binary fission"
                },
                "P1 adhesin": {
                    "Organism": "Mycoplasma pneumoniae",
                    "Role in disease": "Binds ciliated lung epithelium, enabling entry into cells"
                },
                "Flagella and pili": {
                    "Organism": "Legionella pneumophila",
                    "Role in disease": "Attach the rod to respiratory epithelium and macrophages"
                },
                "Coiling phagocytosis": {
                    "Organism": "Legionella pneumophila (in macrophages)",
                    "Role in disease": "Uptake after which phagosome-lysosome fusion is blocked"
                },
                "Endosome-lysosome fusion block": {
                    "Organism": "Chlamydia species (in epithelial cells)",
                    "Role in disease": "Lets the endosome become a home for rapid division"
                }
            }
        }
    ]
}
