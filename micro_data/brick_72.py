BRICK = {
    "brick_num": 72,
    "brick_title": "Spectrum of Activity and Indications-4 50S inhibitors",
    "games": [
        {
            "slug": "fifty_s_agent_spectrum",
            "title": "50S Inhibitors: Coverage and Gaps",
            "subtitle": "Match each 50S agent to what it covers and its main gap or caveat",
            "categories": ["Coverage", "Gap or caveat"],
            "data": {
                "Macrolides (e.g., azithromycin)": {
                    "Coverage": "Atypicals plus S. pneumoniae, H. influenzae, M. catarrhalis",
                    "Gap or caveat": "Raise QT prolongation risk; monotherapy hinges on pneumococcal resistance"
                },
                "Clindamycin": {
                    "Coverage": "Aerobic Gram-positive cocci and anaerobes above the diaphragm",
                    "Gap or caveat": "No reliable aerobic Gram-negative bacilli or Enterococcus activity"
                },
                "Linezolid": {
                    "Coverage": "Gram-positives including MRSA and VRE (E. faecium)",
                    "Gap or caveat": "Provides no Gram-negative coverage at all"
                },
                "Quinupristin/dalfopristin": {
                    "Coverage": "Several important Gram-positive organisms, including MRSA",
                    "Gap or caveat": "Spectrum differs; not interchangeable with linezolid for VRE"
                }
            }
        },
        {
            "slug": "fastidious_pathogen_treatment",
            "images": {"Lyme disease": "pic_img/msk-55-035.jpg", "Ehrlichiosis": "pic_img/fig-micro-69-09.jpg", "Rocky Mountain Spotted Fever": "pic_img/fig-micro-69-08.jpg"},
            "title": "Treating Fastidious Pathogens",
            "subtitle": "Match each disease to its organism and first-line treatment",
            "categories": ["Organism", "First-line treatment"],
            "data": {
                "Rocky Mountain Spotted Fever": {
                    "Organism": "Rickettsia rickettsii",
                    "First-line treatment": "Doxycycline"
                },
                "Lyme disease": {
                    "Organism": "Borrelia burgdorferi",
                    "First-line treatment": "Doxycycline; amoxicillin or cefuroxime in selected patients"
                },
                "Ehrlichiosis": {
                    "Organism": "Ehrlichia chaffeensis",
                    "First-line treatment": "Doxycycline, with a macrolide such as azithromycin as alternative"
                },
                "Legionnaires' disease": {
                    "Organism": "Legionella pneumophila",
                    "First-line treatment": "Azithromycin or levofloxacin"
                }
            }
        },
        {
            "slug": "outpatient_cap_choices",
            "title": "Outpatient CAP: Weighing the Options",
            "subtitle": "Match each agent to its role in CAP and the patient factor or limit tied to it",
            "categories": ["Role in community-acquired pneumonia", "Patient factor or limitation"],
            "data": {
                "Amoxicillin/clavulanate": {
                    "Role in community-acquired pneumonia": "Option for an otherwise healthy outpatient",
                    "Patient factor or limitation": "Ruled out by a penicillin allergy"
                },
                "Doxycycline": {
                    "Role in community-acquired pneumonia": "Healthy-outpatient option chosen when allergy and QT history collide",
                    "Patient factor or limitation": "Photosensitive reactions; advise sun protection"
                },
                "Azithromycin": {
                    "Role in community-acquired pneumonia": "Monotherapy only where local pneumococcal resistance allows",
                    "Patient factor or limitation": "Increases the risk of QT prolongation"
                },
                "Ciprofloxacin": {
                    "Role in community-acquired pneumonia": "Not considered a respiratory fluoroquinolone",
                    "Patient factor or limitation": "Poor activity against Streptococcus pneumoniae"
                },
                "Levofloxacin": {
                    "Role in community-acquired pneumonia": "Respiratory fluoroquinolone for outpatients with comorbidities",
                    "Patient factor or limitation": "Also a first-line choice for Legionnaires' disease"
                }
            }
        },
        {
            "slug": "bug_to_agent",
            "title": "Which Agent Covers This Bug?",
            "subtitle": "Match each pathogen group to the agent that covers it and the key point",
            "categories": ["Covering agent", "Key point"],
            "data": {
                "Vancomycin-resistant E. faecium (VRE)": {
                    "Covering agent": "Linezolid",
                    "Key point": "Quinupristin/dalfopristin should not be treated as a substitute here"
                },
                "MRSA": {
                    "Covering agent": "Linezolid or quinupristin/dalfopristin",
                    "Key point": "These agents' coverage resembles vancomycin's Gram-positive reach"
                },
                "Atypical respiratory pathogens": {
                    "Covering agent": "Macrolides, or doxycycline",
                    "Key point": "Mycoplasma pneumoniae, Chlamydia pneumoniae, Legionella pneumophila"
                },
                "Anaerobes above the diaphragm": {
                    "Covering agent": "Clindamycin",
                    "Key point": "Same drug also covers many aerobic Gram-positive cocci"
                },
                "S. pneumoniae in CAP": {
                    "Covering agent": "A respiratory fluoroquinolone such as levofloxacin",
                    "Key point": "Ciprofloxacin's weak activity here disqualifies it"
                }
            }
        }
    ]
}
