# This is the content for 'plant_recommendations.py'

# 1. Define your class names in the exact order the model was trained on
CLASS_NAMES = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 
    'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
    'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 
    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
    'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot',
    'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 
    'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 
    'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
    'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
    'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

# 2. Create the recommendations dictionary
# I have added a few detailed examples.
# The rest are placeholders you can fill in.

# --- Placeholder Template ---
def get_placeholder(disease_name):
    """Creates a generic placeholder message."""
    return f"""
### ⚠️ {disease_name.replace('___', ' ')}
**Description:** A common condition affecting this plant. Specific symptoms may vary.
**Common Treatment:** Please consult a local agricultural extension office or a plant pathologist for an accurate diagnosis and specific treatment plan. Proper identification is crucial for effective management.
"""

# --- Initialize dictionary with placeholders ---
RECOMMENDATIONS = {}
for item in CLASS_NAMES:
    if "healthy" not in item:
        RECOMMENDATIONS[item] = get_placeholder(item)

# --- Overwrite with specific, detailed recommendations ---

# -- Apple
RECOMMENDATIONS['Apple___healthy'] = """
### ✅ Apple Healthy
**Description:** The leaf shows no visible signs of disease or nutrient deficiency. The color is uniform and there are no spots, lesions, or deformities.
**Action:** No immediate action is required. Continue with your regular schedule of watering, fertilization, and preventative care to maintain plant health.
"""
RECOMMENDATIONS['Apple___Apple_scab'] = """
### ⚠️ Apple Scab
**Description:** This is a fungal disease caused by *Venturia inaequalis*. It appears as olive-green to black spots on leaves, fruit, and twigs. Leaves may become twisted and yellow, and fall off prematurely.
**Common Treatment:**
1.  **Sanitation:** Rake up and destroy fallen leaves in autumn to reduce fungal spores.
2.  **Pruning:** Prune trees to improve air circulation, which helps leaves dry faster.
3.  **Fungicides:** Apply appropriate fungicides starting in early spring, from bud-break until mid-summer.
"""
RECOMMENDATIONS['Apple___Black_rot'] = """
### ⚠️ Apple Black Rot
**Description:** Caused by the fungus *Botryosphaeria obtusa*, this disease can affect fruit, leaves, and branches. On leaves, it appears as small, purple spots that enlarge into circular, "frogeye" lesions with tan centers.
**Common Treatment:**
1.  **Sanitation:** Remove and destroy mummified fruit, dead twigs, and cankered branches.
2.  **Pruning:** Prune out infected wood during dormancy.
3.  **Fungicides:** Fungicide sprays used for Apple Scab often provide control for Black Rot as well.
"""
RECOMMENDATIONS['Apple___Cedar_apple_rust'] = """
### ⚠️ Apple Cedar Apple Rust
**Description:** A fungal disease requiring both an apple/crabapple and a cedar/juniper tree to complete its life cycle. It causes small, pale yellow spots on leaves that enlarge and turn orange, often with tiny black dots in the center.
**Common Treatment:**
1.  **Remove Host:** Remove nearby cedar or juniper trees if possible.
2.  **Resistant Varieties:** Plant apple varieties that are resistant to rust.
3.  **Fungicides:** Apply fungicides at the pink and petal-fall stages of apple blossom.
"""

# -- Corn
RECOMMENDATIONS['Corn_(maize)___healthy'] = """
### ✅ Corn (Maize) Healthy
**Description:** The leaf is green and healthy, with no signs of spots, streaks, or blight.
**Action:** Continue standard agricultural practices for irrigation and fertilization.
"""
RECOMMENDATIONS['Corn_(maize)___Northern_Leaf_Blight'] = """
### ⚠️ Corn (Maize) Northern Leaf Blight
**Description:** A fungal disease (*Exserohilum turcicum*) that produces long, elliptical, grayish-green or tan lesions on the leaves. It can significantly reduce yield.
**Common Treatment:**
1.  **Resistant Hybrids:** Planting resistant corn hybrids is the most effective management method.
2.  **Tillage:** Burying infected crop debris can help reduce the fungus.
3.  **Fungicides:** Foliar fungicides can be effective if applied early.
"""

# -- Potato
RECOMMENDATIONS['Potato___healthy'] = """
### ✅ Potato Healthy
**Description:** The leaf is vibrant and shows no signs of blight, spots, or yellowing.
**Action:** Continue monitoring for pests and signs of disease, especially during wet or humid weather.
"""
RECOMMENDATIONS['Potato___Early_blight'] = """
### ⚠️ Potato Early Blight
**Description:** A fungal disease (*Alternaria solani*) causing dark, "target-like" spots (with concentric rings) on lower, older leaves first. It can reduce tuber size and yield.
**Common Treatment:**
1.  **Crop Rotation:** Do not plant potatoes or tomatoes in the same spot for 3-4 years.
2.  **Sanitation:** Remove and destroy infected plant debris.
3.  **Fungicides:** Apply copper-based or other recommended fungicides preventatively, especially during humid weather.
"""
RECOMMENDATIONS['Potato___Late_blight'] = """
### ⚠️ Potato Late Blight
**Description:** A devastating oomycete (*Phytophthora infestans*) disease. It appears as pale green, water-soaked spots, often at leaf edges. A white, fuzzy mold may appear on the underside. It spreads *very* rapidly and can destroy an entire crop.
**Common Treatment:**
1.  **Certified Seed:** Plant only certified, disease-free potato seed.
2.  **Air Circulation:** Ensure good spacing and airflow.
3.  **Fungicides:** A strict, preventative fungicide spray schedule is essential, especially when weather forecasts predict cool, wet conditions.
"""

# -- Tomato
RECOMMENDATIONS['Tomato___healthy'] = """
### ✅ Tomato Healthy
**Description:** The leaf is a healthy green, with no spots, yellowing, or signs of stress or pests.
**Action:** Continue regular watering and fertilization. Monitor for common tomato pests and diseases.
"""
RECOMMENDATIONS['Tomato___Late_blight'] = """
### ⚠️ Tomato Late Blight
**Description:** The same devastating disease (*Phytophthora infestans*) that affects potatoes. It appears as large, dark, water-soaked blotches on leaves and can also infect stems and fruit.
**Common Treatment:**
1.  **Vigilance:** This disease is an emergency. Remove and destroy infected plants *immediately* (do not compost).
2.  **Fungicides:** Apply fungicides (e.g., copper-based or chlorothalonil) preventatively, especially during cool, wet weather.
3.  **Spacing:** Ensure good air circulation to help leaves dry.
"""
RECOMMENDATIONS['Tomato___Spider_mites Two-spotted_spider_mite'] = """
### 🕷️ Tomato Spider Mites
**Description:** These are not a disease, but a common pest. Mites are tiny, spider-like pests that suck sap from the leaves, causing tiny yellow or white speckles (stippling). You may also see fine webbing.
**Common Treatment:**
1.  **Water Spray:** A strong jet of water can knock them off plants.
2.  **Insecticidal Soap/Neem Oil:** Apply to the undersides of leaves, where mites live.
3.  **Predatory Mites:** Release beneficial predatory mites as a biological control.
"""