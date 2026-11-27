BRICK = {
    "brick_num": 63,
    "brick_title": "Antibiotic Stewardship",
    "games": [
        {
            "slug": "resistance_mechanisms",
            "title": "How Bacteria Defeat Antibiotics",
            "subtitle": "Match each resistance mechanism to what the bacterium does and an example",
            "categories": ["What the bacterium does", "Result or example"],
            "data": {
                "Enzymatic drug inactivation": {
                    "What the bacterium does": "Enzymes modify or destroy the drug before it binds",
                    "Result or example": "Beta-lactamases hydrolyze the beta-lactam ring"
                },
                "Alteration of the drug target": {
                    "What the bacterium does": "Changes the structure the drug is meant to bind",
                    "Result or example": "Reduced binding or activity at the target site"
                },
                "Decreased drug penetration": {
                    "What the bacterium does": "Changes its permeability so less drug gets in",
                    "Result or example": "Less drug reaches its intracellular or periplasmic target"
                },
                "Increased drug efflux": {
                    "What the bacterium does": "Pumps actively remove the drug from the cell",
                    "Result or example": "Effective concentrations never accumulate inside"
                },
                "Metabolic bypass or pathway alteration": {
                    "What the bacterium does": "Develops an alternative pathway around the blocked step",
                    "Result or example": "The inhibited process is circumvented"
                }
            }
        },
        {
            "slug": "resistance_concepts",
            "title": "Resistance Vocabulary",
            "subtitle": "Match each resistance term to its definition and a key example or point",
            "categories": ["Definition", "Example or key point"],
            "data": {
                "Intrinsic resistance": {
                    "Definition": "Inherent characteristic of the species, not a new trait",
                    "Example or key point": "E. coli resists vancomycin; it cannot cross the outer membrane"
                },
                "Acquired resistance": {
                    "Definition": "Arises by mutation or gaining genes from other bacteria",
                    "Example or key point": "Genes move between bacteria by horizontal gene transfer"
                },
                "Selection pressure": {
                    "Definition": "Drug kills susceptible bacteria, resistant ones survive and grow",
                    "Example or key point": "Antibiotics select resistance; bacteria do not choose it"
                },
                "Extended-spectrum beta-lactamases (ESBLs)": {
                    "Definition": "Enzymes made mainly by Gram-negatives against many beta-lactams",
                    "Example or key point": "Inactivate many penicillins and cephalosporins"
                },
                "Carbapenem-resistant Enterobacterales (CRE)": {
                    "Definition": "Enterobacterales resistant to one or more carbapenems",
                    "Example or key point": "Carbapenemase production is an important, not sole, cause"
                }
            }
        },
        {
            "slug": "collateral_damage",
            "images": {"Clostridioides difficile": "pic_img/mipic-264.jpg", "Candida": "pic_img/mipic-067.jpg"},
            "title": "Collateral Damage of Antibiotic Use",
            "subtitle": "Match each drug class or organism to the harm and its stewardship lesson",
            "categories": ["Harm linked to antibiotic use", "Stewardship takeaway"],
            "data": {
                "Aminoglycosides": {
                    "Harm linked to antibiotic use": "Nephrotoxicity",
                    "Stewardship takeaway": "Pharmacokinetic monitoring is a named ASP intervention"
                },
                "Fluoroquinolones": {
                    "Harm linked to antibiotic use": "Tendon injury",
                    "Stewardship takeaway": "Class-specific toxicity adds risk without benefit if unneeded"
                },
                "Tetracyclines": {
                    "Harm linked to antibiotic use": "Photosensitivity, with increased sunburn risk",
                    "Stewardship takeaway": "Characteristic toxicity of an unnecessary prescription"
                },
                "Penicillins": {
                    "Harm linked to antibiotic use": "Commonly reported allergy, rash to anaphylaxis",
                    "Stewardship takeaway": "Many labeled patients are not truly allergic on evaluation"
                },
                "Clostridioides difficile": {
                    "Harm linked to antibiotic use": "Diarrhea and colitis, mild to life-threatening",
                    "Stewardship takeaway": "Gut flora disruption permits pathogen overgrowth"
                },
                "Candida": {
                    "Harm linked to antibiotic use": "Oral thrush or vulvovaginal candidiasis",
                    "Stewardship takeaway": "Loss of bacterial flora permits fungal overgrowth"
                }
            }
        },
        {
            "slug": "therapy_decisions",
            "title": "Empiric to Definitive Therapy",
            "subtitle": "Match each step or tool to when it applies and what guides it",
            "categories": ["When it applies", "What guides or defines it"],
            "data": {
                "Empiric therapy": {
                    "When it applies": "Before the organism and susceptibilities are known",
                    "What guides or defines it": "Site, likely pathogens, severity, risk factors, local patterns"
                },
                "Cumulative antibiogram": {
                    "When it applies": "Estimating likely coverage in a particular hospital",
                    "What guides or defines it": "Local population susceptibility data over a defined period"
                },
                "Definitive (targeted) therapy": {
                    "When it applies": "After culture and susceptibility results return",
                    "What guides or defines it": "Safe, effective, narrow-spectrum and cost-effective choice"
                },
                "De-escalation": {
                    "When it applies": "Once an equally effective narrower option is identified",
                    "What guides or defines it": "Switching from broad coverage to a narrower agent"
                },
                "Preauthorization": {
                    "When it applies": "Before a reserve or broad-spectrum agent is dispensed",
                    "What guides or defines it": "Restricts selected agents to clinically appropriate use"
                }
            }
        }
    ]
}
