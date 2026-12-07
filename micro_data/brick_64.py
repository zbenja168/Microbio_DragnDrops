BRICK = {
    "brick_num": 64,
    "brick_title": "Enterobacteriaceae (Part 1 of 2)",
    "games": [
        {
            "slug": "ecoli_pathotypes",
            "title": "E. coli Pathotypes",
            "subtitle": "Match each E. coli pathotype to its key virulence factor, site, and disease",
            "categories": ["Key virulence factor", "Site of action", "Classic disease"],
            "data": {
                "ETEC": {
                    "Key virulence factor": "Fimbriae plus heat-labile and heat-stable enterotoxins",
                    "Site of action": "Small intestine brush border, noninvasive",
                    "Classic disease": "Traveler's diarrhea (noninflammatory, watery)"
                },
                "EPEC": {
                    "Key virulence factor": "Attaching-and-effacing lesions with actin pedestals",
                    "Site of action": "Small intestine microvilli, noninvasive",
                    "Classic disease": "Watery diarrhea in infants in developing countries"
                },
                "EIEC": {
                    "Key virulence factor": "Invades cells and spreads laterally to neighbors",
                    "Site of action": "Large intestine, invasive",
                    "Classic disease": "Dysentery resembling Shigella infection"
                },
                "EHEC (O157:H7)": {
                    "Key virulence factor": "Shiga toxin; does not ferment sorbitol",
                    "Site of action": "Colon enterocytes, toxin reaches glomerular endothelium",
                    "Classic disease": "Hemorrhagic colitis and hemolytic uremic syndrome"
                },
                "UPEC": {
                    "Key virulence factor": "P pili for adherence plus hemolysin",
                    "Site of action": "Uroepithelium, ascending the urinary tract",
                    "Classic disease": "Cystitis progressing to pyelonephritis"
                }
            }
        },
        {
            "slug": "genus_lab_profiles",
            "images": {"Escherichia coli": "pic_img/mipic-313.jpg", "Klebsiella": "pic_img/mipic-321.jpg", "Proteus": "pic_img/mipic-324.jpg"},
            "title": "Enterobacteriaceae Lab Profiles",
            "subtitle": "Match each organism to its lactose, motility, and H2S results",
            "categories": ["Lactose on MacConkey", "Motility", "H2S on TSI"],
            "data": {
                "Escherichia coli": {
                    "Lactose on MacConkey": "Rapid fermenter, pink; green metallic sheen on EMB",
                    "Motility": "Motile via flagella; also beta-hemolytic",
                    "H2S on TSI": "H2S negative"
                },
                "Klebsiella": {
                    "Lactose on MacConkey": "Strong lactose fermenter, pink colonies",
                    "Motility": "Nonmotile",
                    "H2S on TSI": "H2S negative (K. pneumoniae)"
                },
                "Proteus": {
                    "Lactose on MacConkey": "Non-lactose fermenter",
                    "Motility": "Motile with a unique swarming pattern",
                    "H2S on TSI": "H2S positive, black precipitate"
                },
                "Salmonella": {
                    "Lactose on MacConkey": "Non-lactose fermenter, colorless colonies",
                    "Motility": "Motile",
                    "H2S on TSI": "H2S positive"
                },
                "Citrobacter": {
                    "Lactose on MacConkey": "Lactose fermenter",
                    "Motility": "Some species motile",
                    "H2S on TSI": "H2S positive despite fermenting lactose"
                }
            }
        },
        {
            "slug": "lab_media_tests",
            "images": {"MacConkey agar": "pic_img/fig-micro-56-16.jpg", "Eosin methylene blue (EMB) agar": "pic_img/fig-micro-56-17.jpg", "Triple sugar iron (TSI) agar": "pic_img/fig-micro-56-14.jpg"},
            "title": "Media and Tests for Enteric Rods",
            "subtitle": "Match each medium or test to what it shows and the E. coli result",
            "categories": ["What it shows", "E. coli result"],
            "data": {
                "MacConkey agar": {
                    "What it shows": "Selects gram-negatives; pink if lactose fermented",
                    "E. coli result": "Pink colonies"
                },
                "Eosin methylene blue (EMB) agar": {
                    "What it shows": "Selects gram-negatives; lactose fermenters stain black",
                    "E. coli result": "Green metallic sheen"
                },
                "Triple sugar iron (TSI) agar": {
                    "What it shows": "Sugar fermentation, gas, and H2S production",
                    "E. coli result": "No black H2S precipitate"
                },
                "Blood agar": {
                    "What it shows": "Hemolysis pattern, rarely used to separate this family",
                    "E. coli result": "Beta-hemolytic, unique among these members"
                },
                "O and H antigen serotyping": {
                    "What it shows": "LPS O antigen and flagellar H antigen identify strains",
                    "E. coli result": "O157:H7 flags an EHEC outbreak strain"
                }
            }
        },
        {
            "slug": "infections_by_site",
            "title": "E. coli Beyond the Gut",
            "subtitle": "Match each infection to its key organism or factor and its hallmark point",
            "categories": ["Key organism or factor", "Hallmark point"],
            "data": {
                "Neonatal meningitis": {
                    "Key organism or factor": "E. coli with K1 capsule",
                    "Hallmark point": "K1 mimics N. meningitidis serogroup B capsule; also GBS, Listeria"
                },
                "Community-acquired UTI": {
                    "Key organism or factor": "E. coli, the most common cause",
                    "Hallmark point": "S. saprophyticus also in young sexually active women"
                },
                "Nosocomial UTI": {
                    "Key organism or factor": "E. coli still first, plus Klebsiella, Enterobacter, Serratia",
                    "Hallmark point": "Antibiotic resistance is common"
                },
                "Intra-abdominal infection": {
                    "Key organism or factor": "Gut E. coli after bowel perforation",
                    "Hallmark point": "Polymicrobial with aerobes and anaerobes"
                },
                "Sepsis": {
                    "Key organism or factor": "LPS endotoxin of gram-negative cell wall",
                    "Hallmark point": "Organ dysfunction from dysregulated host response"
                }
            }
        }
    ]
}
