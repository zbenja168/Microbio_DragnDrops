BRICK = {
    "brick_num": 56,
    "brick_title": "Gram-Positive and Negative Algorithms",
    "games": [
        {
            "slug": "lab_agars",
            "images": {"Sabouraud dextrose agar": "pic_img/fig-micro-56-08.jpg", "Thayer-Martin agar": "pic_img/fig-micro-56-09.jpg", "Mannitol salt agar": "pic_img/fig-micro-06-05.jpg", "MacConkey agar": "pic_img/fig-micro-56-16.jpg", "Eosin methylene blue agar": "pic_img/fig-micro-56-17.jpg"},
            "title": "Selective vs Differential Agars",
            "subtitle": "Match each agar to its type, key ingredients, and what a positive looks like",
            "categories": ["Agar type", "Key ingredients", "What it selects for or shows"],
            "data": {
                "Sabouraud dextrose agar": {
                    "Agar type": "Selective only",
                    "Key ingredients": "Acidic pH plus antibiotics that inhibit bacteria",
                    "What it selects for or shows": "Grows fungi such as Candida and Aspergillus"
                },
                "Thayer-Martin agar": {
                    "Agar type": "Selective only, for pathogenic Neisseria",
                    "Key ingredients": "Vancomycin, colistin, trimethoprim, and nystatin",
                    "What it selects for or shows": "Isolates N. gonorrhoeae and N. meningitidis from flora"
                },
                "Blood agar": {
                    "Agar type": "Differential only",
                    "Key ingredients": "Sheep's blood",
                    "What it selects for or shows": "Alpha, beta, or gamma hemolytic patterns"
                },
                "Mannitol salt agar": {
                    "Agar type": "Selective and differential, for staphylococci",
                    "Key ingredients": "7.5% NaCl, mannitol, and phenol red",
                    "What it selects for or shows": "S. aureus colonies yellow; other staphylococci pink"
                },
                "MacConkey agar": {
                    "Agar type": "Selective and differential, neutral red indicator",
                    "Key ingredients": "Bile salts, crystal violet, lactose, neutral red",
                    "What it selects for or shows": "Lactose fermenters pink/red; non-fermenters colorless"
                },
                "Eosin methylene blue agar": {
                    "Agar type": "Selective and differential, dye-based",
                    "Key ingredients": "Eosin Y, methylene blue, and lactose",
                    "What it selects for or shows": "Lactose fermenters purple/black; E. coli metallic green"
                }
            }
        },
        {
            "slug": "gram_positive_tests",
            "title": "Gram-Positive Splitting Tests",
            "subtitle": "Match each test to the organisms it separates and how a positive reads",
            "categories": ["Organisms it separates", "Result pattern", "How the test is read"],
            "data": {
                "Catalase": {
                    "Organisms it separates": "Staphylococcus spp. versus Streptococcus spp.",
                    "Result pattern": "All staphylococci positive; all streptococci negative",
                    "How the test is read": "Bubbles of oxygen when bacteria meet H2O2"
                },
                "Coagulase": {
                    "Organisms it separates": "S. aureus versus the other staphylococci",
                    "Result pattern": "Only S. aureus is positive",
                    "How the test is read": "Clot forms as fibrinogen in serum becomes fibrin"
                },
                "Novobiocin": {
                    "Organisms it separates": "S. epidermidis versus S. saprophyticus",
                    "Result pattern": "S. epidermidis sensitive; S. saprophyticus resistant",
                    "How the test is read": "Clear ring around a drug disk means susceptible"
                },
                "Optochin": {
                    "Organisms it separates": "S. pneumoniae versus viridans streptococci",
                    "Result pattern": "S. pneumoniae sensitive; viridans group resistant",
                    "How the test is read": "Disk on blood agar; growth up to disk means resistant"
                },
                "Bacitracin": {
                    "Organisms it separates": "S. pyogenes versus S. agalactiae",
                    "Result pattern": "Group A sensitive; group B resistant",
                    "How the test is read": "Disk on a beta-hemolytic culture, zone checked"
                },
                "Bile solubility": {
                    "Organisms it separates": "S. pneumoniae versus viridans, S. gallolyticus, Enterococcus",
                    "Result pattern": "S. pneumoniae lysed; the others resist dissolving",
                    "How the test is read": "Tube clears if lysed; stays cloudy if insoluble"
                }
            }
        },
        {
            "slug": "streptococcal_branches",
            "images": {"S. pneumoniae": "pic_img/mipic-293.jpg", "Enterococcus": "pic_img/fig-micro-11-04.jpg"},
            "title": "Walking the Streptococcal Branches",
            "subtitle": "Match each catalase-negative coccus to its hemolysis and deciding result",
            "categories": ["Hemolysis on blood agar", "Deciding result", "Extra feature"],
            "data": {
                "S. pneumoniae": {
                    "Hemolysis on blood agar": "Alpha: partial, greenish discoloration",
                    "Deciding result": "Optochin sensitive and bile soluble",
                    "Extra feature": "Encapsulated"
                },
                "Viridans streptococci": {
                    "Hemolysis on blood agar": "Alpha, like the pneumococcus",
                    "Deciding result": "Optochin resistant and bile insoluble",
                    "Extra feature": "No capsule; includes S. mutans and S. mitis"
                },
                "S. pyogenes": {
                    "Hemolysis on blood agar": "Beta: complete, clear zone",
                    "Deciding result": "Bacitracin sensitive, PYR positive",
                    "Extra feature": "Group A streptococcus"
                },
                "S. agalactiae": {
                    "Hemolysis on blood agar": "Beta, with a clear zone too",
                    "Deciding result": "Bacitracin resistant, PYR negative",
                    "Extra feature": "Group B streptococcus"
                },
                "Enterococcus": {
                    "Hemolysis on blood agar": "Gamma (or alpha); E. faecalis is the gamma example",
                    "Deciding result": "Grows in 6.5% NaCl, PYR positive",
                    "Extra feature": "Includes E. faecium and E. faecalis"
                },
                "S. bovis (S. gallolyticus)": {
                    "Hemolysis on blood agar": "Gamma: no change in the agar",
                    "Deciding result": "No growth in 6.5% NaCl, PYR negative",
                    "Extra feature": "Nonenterococcus that still grows in bile"
                }
            }
        },
        {
            "slug": "gram_positive_rods_filaments",
            "images": {"Listeria": "pic_img/fig-micro-61-01.jpg", "Clostridium": "pic_img/fig-micro-mipic-306.jpg"},
            "title": "Gram-Positive Rods and Branching Filaments",
            "subtitle": "Match each organism to its shape, oxygen need, and distinguishing note",
            "categories": ["Morphology", "Oxygen requirement", "Distinguishing note"],
            "data": {
                "Bacillus": {
                    "Morphology": "Gram-positive bacillus",
                    "Oxygen requirement": "Aerobic",
                    "Distinguishing note": "Aerobic rod contrasted with Clostridium"
                },
                "Listeria": {
                    "Morphology": "Gram-positive rod, in the aerobic box",
                    "Oxygen requirement": "Aerobic, grouped with Corynebacterium",
                    "Distinguishing note": "Named among the catalase-positive microbes"
                },
                "Clostridium": {
                    "Morphology": "Gram-positive rod",
                    "Oxygen requirement": "Obligate anaerobe",
                    "Distinguishing note": "Grows only in the absence of oxygen"
                },
                "Cutibacterium": {
                    "Morphology": "Gram-positive rod, anaerobic branch",
                    "Oxygen requirement": "Anaerobic, beside Clostridium",
                    "Distinguishing note": "Formerly called Propionibacterium"
                },
                "Nocardia": {
                    "Morphology": "Branching filaments",
                    "Oxygen requirement": "Aerobic filament",
                    "Distinguishing note": "Weakly acid fast"
                },
                "Actinomyces": {
                    "Morphology": "Branching filaments, anaerobic branch",
                    "Oxygen requirement": "Anaerobic filament",
                    "Distinguishing note": "Not acid fast"
                }
            }
        }
    ]
}
