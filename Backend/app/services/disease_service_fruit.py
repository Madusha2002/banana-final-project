
DISEASE_INFO_FRUIT = {
    "Anthacrose": {
        "description": "Anthracnose is a fungal disease affecting banana fruits, causing dark sunken lesions and rotting.",
        "natural_remedies": [
            "Wash fruits with warm water before storage",
            "Use plant-based antifungal sprays",
            "Harvest fruits at proper maturity"
        ],
        "chemical_treatment": [
            "Post-harvest fungicides like Thiabendazole",
            "Apply approved fungicide dips"
        ],
        "prevention_tips": [
            "Avoid fruit injuries during harvesting",
            "Maintain orchard hygiene",
            "Use disease-free planting material"
        ]
    },

    "Healthy Banana": {
        "description": "This banana fruit is healthy and suitable for consumption.",
        "natural_remedies": [],
        "chemical_treatment": [],
        "prevention_tips": [
            "Store fruits in dry, cool conditions",
            "Handle fruits carefully to prevent damage"
        ]
    },

    "Not_Banana_Fruit": {
        "description": "The uploaded image does not appear to be a banana fruit.",
        "natural_remedies": [],
        "chemical_treatment": [],
        "prevention_tips": [
            "Upload a clear image of a banana fruit"
        ]
    },

    "Scaring Beetle": {
    "description": "Scarring beetle damage causes brown/black scarring patches on banana fruit skin, reducing market quality.",
    "natural_remedies": [
        "Remove and destroy heavily damaged fruits",
        "Use neem-based sprays around bunches",
        "Keep field clean to reduce breeding sites"
    ],
    "chemical_treatment": [
        "Apply recommended insecticides according to local guidelines",
        "Use bunch covering + insecticide where appropriate"
    ],
    "prevention_tips": [
        "Cover bunches with protective bags",
        "Maintain orchard sanitation (remove fallen fruits)",
        "Monitor beetle activity and apply control early"
    ]
},
    "Uncertain": {
    "description": "The system is not confident enough to determine the disease from this image.",
    "natural_remedies": [],
    "chemical_treatment": [],
    "prevention_tips": [
        "Upload a clearer image",
        "Capture the leaf/fruit in good lighting",
        "Ensure the disease area is clearly visible"
    ]
}
}


def get_fruit_disease_details(disease_name: str) -> dict:
    """
    Returns disease information for the given fruit disease name.
    """
    return DISEASE_INFO_FRUIT.get(disease_name, {})
