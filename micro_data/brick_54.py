BRICK = {
    "brick_num": 54,
    "brick_title": "Bacterial Reproduction and Genetics",
    "games": [
        {
            "slug": "hgt_mechanisms",
            "title": "Horizontal Gene Transfer Mechanisms",
            "subtitle": "Match each mechanism to what moves, what it requires, and its hallmark",
            "categories": ["What is transferred", "Requirement or vector", "Hallmark feature"],
            "data": {
                "Conjugation": {
                    "What is transferred": "A single strand of plasmid DNA across a mating bridge",
                    "Requirement or vector": "Donor must carry the F plasmid encoding a sex pilus",
                    "Hallmark feature": "Most common mechanism; requires direct physical contact"
                },
                "Transformation": {
                    "What is transferred": "Naked DNA from dying or lysed cells in the environment",
                    "Requirement or vector": "Recipient must be competent to take up free DNA",
                    "Hallmark feature": "Integrates by homologous recombination with similar sequences"
                },
                "Generalized transduction": {
                    "What is transferred": "Random host DNA fragments packaged into the phage capsid",
                    "Requirement or vector": "Lytic phage that mispackages host DNA during lytic growth",
                    "Hallmark feature": "A packaging process; transducing phage does not lyse recipient"
                },
                "Specialized transduction": {
                    "What is transferred": "Host DNA immediately adjacent to the integrated prophage",
                    "Requirement or vector": "Temperate phage whose prophage is imprecisely excised",
                    "Hallmark feature": "An excision process triggered by induction of a lysogenic cell"
                }
            }
        },
        {
            "slug": "mobile_genetic_elements",
            "title": "Plasmids, Transposons and Phages",
            "subtitle": "Match each genetic element to its nature, key property, and clinical relevance",
            "categories": ["What it is", "Key property", "Clinical relevance"],
            "data": {
                "Plasmid": {
                    "What it is": "Circular extrachromosomal DNA molecule",
                    "Key property": "Replicates independently of the bacterial chromosome",
                    "Clinical relevance": "Most often carries antibiotic resistance genes"
                },
                "Transposon": {
                    "What it is": "DNA sequence containing enzyme-coding genes for transposition",
                    "Key property": "Must flank both sides of the gene it carries",
                    "Clinical relevance": "Moves resistance genes between chromosome and plasmid"
                },
                "F plasmid": {
                    "What it is": "Plasmid that makes its host an F+ donor",
                    "Key property": "Encodes production of the sex pilus",
                    "Clinical relevance": "Required for conjugal spread of resistance plasmids"
                },
                "Hfr chromosome": {
                    "What it is": "Chromosome with the F plasmid integrated into it",
                    "Key property": "Formed by site-specific recombination at insertion sites",
                    "Clinical relevance": "Can pass a fragment of flanking chromosomal donor DNA"
                },
                "Prophage": {
                    "What it is": "Temperate phage DNA incorporated into the host genome",
                    "Key property": "Dormant; passed on to child cells without lysis",
                    "Clinical relevance": "Can encode toxins such as cholera and diphtheria toxin"
                }
            }
        },
        {
            "slug": "replication_and_growth",
            "title": "Bacterial Replication and Growth",
            "subtitle": "Match each feature of bacterial reproduction to its role and key fact",
            "categories": ["Role", "Key fact"],
            "data": {
                "Binary fission": {
                    "Role": "Divides one bacterial cell into two clones",
                    "Key fact": "Population doubles each cycle; 30 cycles yield about 1 billion"
                },
                "Bacterial helicase": {
                    "Role": "Unwinds the circular double-stranded chromosome",
                    "Key fact": "Starts at a single origin of replication"
                },
                "DNA polymerase III": {
                    "Role": "Replicates the bacterial DNA strand",
                    "Key fact": "Proofreads the new strand as it synthesizes it"
                },
                "E. coli genome": {
                    "Role": "Template copied before each cell division",
                    "Key fact": "About 5 million base pairs versus 245 million in humans"
                },
                "Spontaneous mutation": {
                    "Role": "Error arising during rapid DNA replication",
                    "Key fact": "Usually harmful or neutral; occasionally confers resistance"
                }
            }
        },
        {
            "slug": "ribosome_subunits",
            "title": "Bacterial vs Human Ribosomes",
            "subtitle": "Match each ribosome or subunit to its owner and makeup",
            "categories": ["Found in", "Size relationship"],
            "data": {
                "70S ribosome": {
                    "Found in": "Bacteria (complete ribosome)",
                    "Size relationship": "Made of a 50S plus a 30S subunit"
                },
                "30S subunit": {
                    "Found in": "Bacteria (small subunit)",
                    "Size relationship": "Target of tetracyclines such as doxycycline"
                },
                "50S subunit": {
                    "Found in": "Bacteria (large subunit)",
                    "Size relationship": "Pairs with the 30S to form the 70S"
                },
                "80S ribosome": {
                    "Found in": "Humans (complete ribosome)",
                    "Size relationship": "Made of a 60S plus a 40S subunit"
                },
                "40S subunit": {
                    "Found in": "Humans (small subunit)",
                    "Size relationship": "Pairs with the 60S to form the 80S"
                }
            }
        }
    ]
}
