

DISEASE_INFO = {
    "Black_Sigatoka": { 
        "description": "Black Sigatoka is a fungal disease that causes dark streaks and spots on banana leaves, reducing photosynthesis and yield.",
        "natural_remedies": [
            "Remove and destroy infected leaves",
            "Apply neem oil spray"
        ],
        "chemical_treatment": [
            "Use Mancozeb-based fungicides",
            "Apply Propiconazole if disease is severe"
        ],
        "prevention_tips": [
            "Ensure good air circulation between plants",
            "Avoid overhead irrigation",
            "Use resistant banana varieties"
        ]
    },

    "Healthy": { 
        "description": "The banana leaf is healthy with no visible disease or pest damage.",
        "natural_remedies": ["No treatment required."],
        "chemical_treatment": ["None required."],
        "prevention_tips": [
            "Maintain proper watering and nutrition",
            "Regular field monitoring"
        ]
    },

    "Insect": { 
        "description": "Leaf damage caused by insects feeding on banana leaves, resulting in holes or chewed edges.",
        "natural_remedies": [
            "Use neem oil spray",
            "Introduce natural predators like lady beetles"
        ],
        "chemical_treatment": [
            "Apply Imidacloprid carefully if infestation is severe"
        ],
        "prevention_tips": [
            "Regular field inspection",
            "Remove heavily infested leaves",
            "Maintain field hygiene"
        ]
    },

    "Not_Banana_Leaf": { 
        "description": "The uploaded image does not appear to be a banana leaf.",
        "natural_remedies": ["N/A"],
        "chemical_treatment": ["N/A"],
        "prevention_tips": [
            "Upload a clear banana leaf image"
        ]
    },

    "Uncertain": { 
        "description": "The system is not confident enough to determine the disease from this image.",
        "natural_remedies": ["N/A"],
        "chemical_treatment": ["N/A"],
        "prevention_tips": [
            "Upload a clearer image",
            "Capture the leaf/fruit in good lighting",
            "Ensure the disease area is clearly visible"
        ]
    }
}


def get_disease_details(disease_name: str) -> dict:
    
    return DISEASE_INFO.get(
        disease_name,
        {
            "description": "Disease information not available.",
            "natural_remedies": ["Information not available."],
            "chemical_treatment": ["Information not available."],
            "prevention_tips": ["Information not available."]
        }
    )