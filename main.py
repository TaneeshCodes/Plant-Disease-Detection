import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# --- Page Configuration ---
# This must be the first Streamlit command
st.set_page_config(
    page_title="Plantify Disease Analyzer",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Import Recommendations ---
# We try to import from plant_recommendations.py
# This keeps your app.py clean and makes recommendations easy to manage.
try:
    # This dictionary will be in your 'plant_recommendations.py' file
    from plant_recommendations import RECOMMENDATIONS, CLASS_NAMES
except ImportError:
    st.warning("`plant_recommendations.py` not found. Using placeholder data.")
    # Placeholder data in case the file is missing
    CLASS_NAMES = ['Apple___healthy', 'Apple___Black_rot', 'Tomato___Late_blight']
    RECOMMENDATIONS = {
        'Apple___healthy': "### ✅ Apple Healthy\n\n**Description:** The leaf shows no signs of disease.\n\n**Action:** Continue regular monitoring and good agricultural practices.",
        'Apple___Black_rot': "### ⚠️ Apple Black Rot\n\n**Description:** A fungal disease that can rot the fruit and create spots on leaves.\n\n**Common Treatment:** Prune infected branches, remove mummified fruit, and apply appropriate fungicides.",
        'Tomato___Late_blight': "### ⚠️ Tomato Late Blight\n\n**Description:** A serious fungal disease that can destroy plants.\n\n**Common Treatment:** Apply fungicides preventatively, ensure good air circulation, and destroy infected plants."
    }

# --- Custom CSS for Plant-Themed Appeal ---
st.markdown("""
<style>
    /* Main app styling */
    .stApp {
        /* background-color: #f0f2f6; */ /* Optional: Light gray background */
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #2E7D32; /* Dark Green */
        color: white;
    }
    [data-testid="stSidebar"] .stSelectbox label {
        color: white;
    }
    [data-testid="stSidebar"] .stMarkdown {
        color: #E8F5E9; /* Light green text for sidebar info */
    }
    
    /* Button styling */
    .stButton>button {
        background-color: #4CAF50; /* Green */
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 16px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #388E3C; /* Darker green on hover */
    }
    
    /* Result box styling */
    .result-box-healthy {
        background-color: #E8F5E9; /* Light green */
        border-left: 6px solid #4CAF50; /* Green border */
        padding: 15px 20px;
        border-radius: 5px;
        color: #000000; 
    }
    .result-box-disease {
        background-color: #FFEBEE; /* Light red */
        border-left: 6px solid #f44336; /* Red border */
        padding: 15px 20px;
        border-radius: 5px;
        color: #000000;
    }
</style>
""", unsafe_allow_html=True)

# --- Model Loading (Cached) ---
@st.cache_resource  # Caches the loaded model for performance
def load_my_model():
    """
    Loads the trained Keras model.
    """
    try:
        # NOTE: You used .h5, but if you re-save, .keras is preferred
        model = tf.keras.models.load_model("plant_model.h5") 
        return model
    except Exception as e:
        st.error(f"Error loading model 'plant_model.h5': {e}", icon="🚨")
        st.error("Please ensure the model file is in the same directory as app.py")
        return None

model = load_my_model()

# --- Prediction Function (More Robust) ---
def model_prediction(image_buffer, model):
    """
    Takes an image buffer and a model, returns prediction and confidence.
    This is now more robust, like your OCT app's function.
    """
    if model is None:
        return None, None
    
    try:
        # Open and resize the image using PIL
        # Your model was trained on (128, 128)
        img = Image.open(image_buffer).resize((128, 128))
        
        # Convert to array
        x = tf.keras.utils.img_to_array(img)
        
        # Handle different image channels (e.g., grayscale, RGBA)
        if x.ndim == 2:  # Grayscale
            x = np.stack((x,) * 3, axis=-1)
        elif x.shape[-1] == 4:  # RGBA (drop alpha channel)
            x = x[..., :3]
        elif x.shape[-1] == 1: # Grayscale with 1 channel
             x = np.concatenate([x, x, x], axis=-1)
             
        # Ensure it's 3 channels for the model
        if x.shape[-1] != 3:
            st.error(f"Uploaded image has {x.shape[-1]} channels. Please upload an RGB image.", icon="🖼️")
            return None, None

        # Preprocess the image (your model expects a batch)
        x = np.expand_dims(x, axis=0)
        # Note: Your original app did not divide by 255.0, so we follow that.
        # If your model *was* trained with normalization, add: x = x / 255.0
        
        # Make prediction
        predictions = model.predict(x)
        predicted_index = np.argmax(predictions)
        confidence = np.max(predictions)
        
        class_label = CLASS_NAMES[predicted_index]
        return class_label, confidence

    except Exception as e:
        st.error(f"An error occurred during image processing: {e}", icon="⚙️")
        return None, None

# --- Sidebar Navigation ---
with st.sidebar:
    st.title("🌿 Plantify Analyzer")
    st.markdown("Automated detection of plant diseases using AI.")
    st.markdown("---")
    
    app_mode = st.selectbox("Navigation", 
                            ["Home", "Disease Identification", "About the Project"])
    
    st.markdown("---")
    st.markdown("This tool is for informational purposes. Always consult a local agricultural expert for a definitive diagnosis.")

# --- Page 1: Home ---
if app_mode == "Home":
    st.title("AI-Powered Plant Disease Detection")
    st.markdown("### Welcome to the Plantify Analysis Platform. Upload your leaf scans for an instant, AI-driven analysis.")
    st.markdown("---")

    with st.container():
        col1, col2 = st.columns([2, 1.5])
        with col1:
            st.markdown("""
            **Early disease detection** is crucial for protecting crop yield and quality. Manual inspection can be slow, difficult, and requires significant expertise.
            
            This platform leverages a state-of-the-art **Deep Learning model** to analyze leaf images, providing rapid and accurate classification for **38 different classes** across 14 plant types, including:
            
            -   **🍎 Apple**
            -   **🌽 Corn (Maize)**
            -   **🍇 Grape**
            -   **🍑 Peach**
            -   **🥔 Potato**
            -   **🍅 Tomato**
            -   ...and many more.
            """)
            st.info("**Get Started:**\n1. Navigate to the **Disease Identification** page.\n2. Upload your plant leaf image.\n3. Receive an instant analysis and recommendation.")
        
        with col2:
            # You can replace this with a real image
            st.image(
                "cropdisease.png", 
                caption="Example of various plant leaf diseases", 
                use_container_width=True
            )

    st.markdown("---")
    
    st.header("Understanding the Detections")
    # Using tabs to showcase the main plant categories, just like your OCT app
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🍎 Apple", "🌽 Corn (Maize)", "🍇 Grape", "🥔 Potato", "🍅 Tomato"])

    with tab1:
        st.subheader("Apple Diseases")
        st.markdown("Detects **Apple Scab**, **Black Rot**, **Cedar Apple Rust**, and **Healthy** leaves.")
        # Optional: st.image("apple_example.png", use_column_width=True)

    with tab2:
        st.subheader("Corn (Maize) Diseases")
        st.markdown("Detects **Cercospora Leaf Spot (Gray Leaf Spot)**, **Common Rust**, **Northern Leaf Blight**, and **Healthy** leaves.")
        # Optional: st.image("corn_example.png", use_column_width=True)

    with tab3:
        st.subheader("Grape Diseases")
        st.markdown("Detects **Black Rot**, **Esca (Black Measles)**, **Leaf Blight**, and **Healthy** leaves.")
        # Optional: st.image("grape_example.png", use_column_width=True)

    with tab4:
        st.subheader("Potato Diseases")
        st.markdown("Detects **Early Blight**, **Late Blight**, and **Healthy** leaves.")
        # Optional: st.image("potato_example.png", use_column_width=True)

    with tab5:
        st.subheader("Tomato Diseases")
        st.markdown("Detects 9 different diseases including **Bacterial Spot**, **Early Blight**, **Late Blight**, **Leaf Mold**, **Septoria Leaf Spot**, and **Tomato Yellow Leaf Curl Virus**.")
        # Optional: st.image("tomato_example.png", use_column_width=True)


# --- Page 2: Disease Identification (Prediction) ---
elif app_mode == "Disease Identification":
    st.title("Plant Leaf Scan Analysis")
    st.markdown("Upload your leaf image below to get an AI-powered analysis. This tool supports `PNG`, `JPG`, and `JPEG` formats.")
    st.markdown("---")

    test_image = st.file_uploader("Upload a Plant Leaf Image:", type=["png", "jpg", "jpeg"])
    
    if test_image is not None:
        col1, col2 = st.columns([1, 1.2])
        
        with col1:
            st.image(test_image, caption="Uploaded Leaf Scan", use_container_width=True)
        
        with col2:
            st.info("Click 'Analyze Scan' to process the image.")
            
            if st.button("Analyze Scan"):
                if model is not None:
                    with st.spinner("Analyzing... Please wait."):
                        
                        # Call the prediction function
                        class_label, confidence = model_prediction(test_image, model)
                        
                        if class_label:
                            st.markdown("---")
                            st.subheader("Analysis Result")
                            
                            # Display result with custom styling
                            if "healthy" in class_label.lower():
                                st.markdown(f'<div class="result-box-healthy"><strong>Diagnosis: {class_label.replace("___", " ")}</strong><br>Confidence: {confidence*100:.2f}%</div>', unsafe_allow_html=True)
                                st.balloons()
                            else:
                                st.markdown(f'<div class="result-box-disease"><strong>Diagnosis: {class_label.replace("___", " ")}</strong><br>Confidence: {confidence*100:.2f}%</div>', unsafe_allow_html=True)
                            
                            # Display the detailed recommendation in an expander
                            with st.expander("Learn more about this condition", expanded=True):
                                recommendation = RECOMMENDATIONS.get(class_label, "No recommendation available.")
                                st.markdown(recommendation, unsafe_allow_html=True)
                else:
                    st.error("Model is not loaded. Cannot perform analysis.", icon="🚨")
    else:
        st.info("Please upload an image to begin analysis.", icon="⬆️")

# --- Page 3: About the Project ---
elif app_mode == "About the Project":
    st.title("About the Project and Dataset")
    st.markdown("This tool is a demonstration of a deep learning model trained on the public **PlantVillage dataset**.")
    st.markdown("---")

    st.subheader("About the Dataset")
    st.markdown(
        """
        The dataset used for training consists of **~87,000 high-resolution RGB images** (JPEG) organized into **38 classes**.

        -   **Source:** The dataset was created by [PlantVillage](https://plantvillage.org/), an organization dedicated to helping smallholder farmers.
        -   **Content:** It features 14 different crop species and 26 different diseases (plus healthy leaves).
        -   **Data Quality:** The images were collected in a controlled environment and are used as a benchmark for plant disease classification models.
        """
    )
    st.subheader("About the Model")
    st.markdown(
        """
        The model is a **Convolutional Neural Network (CNN)**, likely based on an architecture like MobileNet or a custom-built model, which was fine-tuned on this dataset. It was trained to classify the images into one of the 38 categories.
        
        The goal of this project is to showcase the potential of deep learning in agriculture to assist farmers and experts by automating the analysis of leaf images, potentially reducing time and increasing diagnostic accuracy.
        """
    )
    st.warning("This tool is for educational and informational purposes only and is not a substitute for professional agricultural or botanical advice.", icon="⚠️")