BRICK = {
    "brick_num": 53,
    "brick_title": "Bacterial Structure, Growth, and Staining",
    "games": [
        {
            "slug": "bacterial_structures",
            "images": {"Capsule": "pic_img/mipic-249.jpg", "Flagella": "pic_img/fig-micro-23-03.jpg"},
            "title": "Bacterial Structures and Their Jobs",
            "subtitle": "Match each structure to its makeup, function, and clinical note",
            "categories": ["Composition or form", "Main function", "Clinical or lab note"],
            "data": {
                "Flagella": {
                    "Composition or form": "Elongated protein filament cylinders anchored in wall and membrane",
                    "Main function": "Whip-like locomotion and chemotaxis toward or away from chemicals",
                    "Clinical or lab note": "Arrangement aids ID: polar in Pseudomonas, peritrichous in Salmonella"
                },
                "Pili (fimbriae)": {
                    "Composition or form": "Tiny hair-like projections carrying adhesin proteins or glycoproteins",
                    "Main function": "Adhesion to surfaces or to host cells",
                    "Clinical or lab note": "Let bacteria attach to the human intestinal lining"
                },
                "Capsule": {
                    "Composition or form": "Almost always polysaccharide, surrounding the cell wall",
                    "Main function": "Protects the bacterium from host defenses such as phagocytosis",
                    "Clinical or lab note": "Seen as clear halos with India ink or nigrosine"
                },
                "Peptidoglycan cell wall": {
                    "Composition or form": "NAG and NAM in beta-1,4 bonds, peptide cross-links on NAM",
                    "Main function": "Rigid exoskeleton giving shape and preventing osmotic lysis",
                    "Clinical or lab note": "Lysozyme in tears and saliva cleaves its NAG-NAM bonds"
                },
                "Outer membrane": {
                    "Composition or form": "Glycolipid bilayer with porins and lipopolysaccharide",
                    "Main function": "Outer barrier of gram-negatives; porins transport molecules",
                    "Clinical or lab note": "LPS endotoxin can trigger septic shock"
                },
                "Nucleoid": {
                    "Composition or form": "Central region holding the single twisted circular chromosome",
                    "Main function": "Stores the genome, which lacks introns, without a nucleus",
                    "Clinical or lab note": "Chromosome is replicated first during binary fission"
                }
            }
        },
        {
            "slug": "staining_results",
            "images": {"Encapsulated bacteria (capsule stain)": "pic_img/mipic-249.jpg", "Gram-positive bacteria": "pic_img/fig-micro-53-05.jpg", "Gram-negative bacteria": "pic_img/fig-micro-53-07.jpg", "Acid-fast bacteria": "pic_img/fig-micro-53-03.jpg"},
            "title": "Reading the Stain",
            "subtitle": "Match each bacterial group to its envelope feature, stain behavior, and example",
            "categories": ["Key envelope feature", "Stain behavior", "Lecture example"],
            "data": {
                "Gram-positive bacteria": {
                    "Key envelope feature": "Thick peptidoglycan wall with teichoic acids, no outer membrane",
                    "Stain behavior": "Keep crystal violet-iodide after decolorizer: deep purple or blue",
                    "Lecture example": "Staphylococcus clusters and Streptococcus chains"
                },
                "Gram-negative bacteria": {
                    "Key envelope feature": "Thin wall between inner and outer lipid membranes",
                    "Stain behavior": "Retain only the safranin counterstain: pink or red",
                    "Lecture example": "Escherichia coli and Neisseria diplococci"
                },
                "Acid-fast bacteria": {
                    "Key envelope feature": "Large amounts of mycolic acids that resist decolorization",
                    "Stain behavior": "Bright red with carbol fuchsin after acid alcohol wash",
                    "Lecture example": "Mycobacteria and Nocardia"
                },
                "Encapsulated bacteria (capsule stain)": {
                    "Key envelope feature": "Polysaccharide capsule that does not bind most dyes",
                    "Stain behavior": "Background stained with India ink or nigrosine; cells show clear halos",
                    "Lecture example": "Capsule enhances survival and disease within the host"
                }
            }
        },
        {
            "slug": "growth_curve_phases",
            "title": "Phases of the Bacterial Growth Curve",
            "subtitle": "Match each growth phase to what the bacteria are doing and why",
            "categories": ["What is happening", "Population trend", "Driving factor"],
            "data": {
                "Lag phase": {
                    "What is happening": "Bacteria mature and adapt to the growth environment",
                    "Population trend": "Slow reproduction, little increase in number",
                    "Driving factor": "Adjustment to a new environment"
                },
                "Exponential (log) phase": {
                    "What is happening": "New cells formed in proportion to cells present",
                    "Population trend": "Rapid doubling: 1, 2, 4, 8, 16, 32",
                    "Driving factor": "Continues until space or nutrients run out"
                },
                "Stationary phase": {
                    "What is happening": "New cells appearing roughly equal cells dying",
                    "Population trend": "Plateau with no net change",
                    "Driving factor": "Nutrient lack, toxic waste build-up, or lack of space"
                },
                "Death phase": {
                    "What is happening": "Bacterial population diminishes and eventually dies",
                    "Population trend": "Steady decline in viable cells",
                    "Driving factor": "Exhausted resources or, in humans, the host immune response"
                }
            }
        },
        {
            "slug": "oxygen_and_nutrition",
            "title": "Oxygen and Nutrient Requirements",
            "subtitle": "Match each metabolic group to its oxygen relationship and defining feature",
            "categories": ["Relationship to oxygen", "Defining feature"],
            "data": {
                "Obligate anaerobes": {
                    "Relationship to oxygen": "Oxygen is toxic; cannot live in an oxygen atmosphere",
                    "Defining feature": "Lack superoxide dismutase and catalase; exploited by metronidazole"
                },
                "Facultative anaerobes": {
                    "Relationship to oxygen": "Well adapted to oxygen-rich and oxygen-free environments",
                    "Defining feature": "Switch between aerobic respiration and anaerobic fermentation"
                },
                "Obligate aerobes": {
                    "Relationship to oxygen": "Require oxygen for survival and growth",
                    "Defining feature": "Cannot grow when oxygen is absent"
                },
                "Microaerophiles": {
                    "Relationship to oxygen": "Grow best at low oxygen concentrations",
                    "Defining feature": "Sometimes grouped with facultative anaerobes"
                },
                "Fastidious bacteria": {
                    "Relationship to oxygen": "May need a carbon dioxide-rich environment",
                    "Defining feature": "Picky eaters that grow only with specific nutrients such as iron"
                }
            }
        }
    ]
}
