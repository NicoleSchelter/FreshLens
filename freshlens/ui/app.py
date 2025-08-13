"""Main Streamlit application for FreshLens."""

import asyncio
import io
from typing import Any

import numpy as np
import streamlit as st
from PIL import Image

from freshlens.config import get_config
from freshlens.data.cache import ModelCache, SettingsStore
from freshlens.data.models import FoodClass
from freshlens.logic.feedback_handler import FeedbackHandler
from freshlens.logic.fl_coordinator import FLCoordinator
from freshlens.logic.inference_orchestrator import InferenceOrchestrator
from freshlens.logic.metrics_collector import MetricsCollector
from freshlens.services.flower_client import FlowerFLClient
from freshlens.services.gradcam_explainer import GradCAMExplainer
from freshlens.services.local_providers import LocalCO2Provider, LocalTipsProvider
from freshlens.services.model_registry_client import ModelRegistryClient
from freshlens.services.onnx_inference import ONNXInferenceService
from freshlens.ui.components import (
    display_dashboard,
    display_feedback_interface,
    display_heatmap,
    display_prediction_result,
    display_privacy_settings,
    display_tips_and_co2,
)


def initialize_services() -> dict[str, Any]:
    """Initialize all FreshLens services."""
    if "services" not in st.session_state:
        with st.spinner("Initializing FreshLens services..."):
            # Core services
            inference_service = ONNXInferenceService()
            explainability_service = GradCAMExplainer()
            model_registry = ModelRegistryClient()
            fl_client = FlowerFLClient()
            
            # Logic layer
            orchestrator = InferenceOrchestrator(inference_service, explainability_service)
            feedback_handler = FeedbackHandler(fl_client)
            fl_coordinator = FLCoordinator(fl_client, model_registry, feedback_handler)
            metrics_collector = MetricsCollector()
            
            # Data layer
            model_cache = ModelCache()
            settings_store = SettingsStore()
            
            # Optional providers
            tips_provider = LocalTipsProvider()
            co2_provider = LocalCO2Provider()
            
            # Load model if available
            model_path = model_cache.get_current_model_path()
            if model_path:
                try:
                    inference_service.load_model(model_path)
                    st.success("Model loaded successfully!")
                except Exception as e:
                    st.error(f"Failed to load model: {e}")
            else:
                st.warning("No model found. Please ensure a model is available in the cache.")
            
            services = {
                "orchestrator": orchestrator,
                "feedback_handler": feedback_handler,
                "fl_coordinator": fl_coordinator,
                "metrics_collector": metrics_collector,
                "model_cache": model_cache,
                "settings_store": settings_store,
                "tips_provider": tips_provider,
                "co2_provider": co2_provider,
            }
            
            st.session_state.services = services
    
    return st.session_state.services


def main() -> None:
    """Main Streamlit application."""
    st.set_page_config(
        page_title="FreshLens - Food Freshness Detection",
        page_icon="🥬",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    
    # Initialize services
    services = initialize_services()
    config = get_config()
    
    # Sidebar navigation
    st.sidebar.title("🥬 FreshLens")
    st.sidebar.markdown("*Federated Food Freshness Detection*")
    
    page = st.sidebar.selectbox(
        "Navigate",
        ["🔍 Food Scanner", "📊 Dashboard", "⚙️ Settings", "ℹ️ About"]
    )
    
    # Privacy status in sidebar
    settings_store = services["settings_store"]
    privacy_settings = settings_store.get_privacy_settings()
    fl_enabled = settings_store.is_fl_enabled()
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Privacy Status**")
    st.sidebar.markdown(f"🔒 FL Participation: {'✅' if fl_enabled else '❌'}")
    st.sidebar.markdown(f"📊 Data Sharing: {'❌' if not privacy_settings.get('data_sharing') else '✅'}")
    
    # Main content
    if page == "🔍 Food Scanner":
        food_scanner_page(services)
    elif page == "📊 Dashboard":
        dashboard_page(services)
    elif page == "⚙️ Settings":
        settings_page(services)
    elif page == "ℹ️ About":
        about_page()


def food_scanner_page(services: dict[str, Any]) -> None:
    """Main food scanning interface."""
    st.title("🔍 Food Freshness Scanner")
    st.markdown("Take or upload a photo of your food to check its freshness!")
    
    orchestrator = services["orchestrator"]
    feedback_handler = services["feedback_handler"]
    metrics_collector = services["metrics_collector"]
    tips_provider = services["tips_provider"]
    co2_provider = services["co2_provider"]
    
    # Check if system is ready
    if not orchestrator.is_ready():
        st.error("System not ready. Please check model loading status.")
        st.json(orchestrator.get_status())
        return
    
    # Image input
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📸 Upload Food Image")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=["jpg", "jpeg", "png"],
            help="Upload a clear photo of your food item"
        )
        
        # Camera input (if supported)
        camera_image = st.camera_input("Or take a photo")
        
        # Use camera image if available, otherwise uploaded file
        image_source = camera_image if camera_image else uploaded_file
        
        if image_source:
            # Display image
            image = Image.open(image_source)
            st.image(image, caption="Your food image", use_column_width=True)
            
            # Prediction controls
            col_predict, col_heatmap = st.columns(2)
            
            with col_predict:
                predict_button = st.button("🔍 Analyze Freshness", type="primary")
            
            with col_heatmap:
                generate_heatmap = st.checkbox("Generate explanation heatmap", value=False)
            
            if predict_button:
                with st.spinner("Analyzing food freshness..."):
                    try:
                        # Convert image to bytes
                        img_bytes = io.BytesIO()
                        image.save(img_bytes, format="PNG")
                        img_bytes = img_bytes.getvalue()
                        
                        # Run prediction
                        prediction, heatmap = asyncio.run(
                            orchestrator.predict_with_explanation(
                                img_bytes, 
                                generate_heatmap=generate_heatmap
                            )
                        )
                        
                        # Store results in session state
                        st.session_state.last_prediction = prediction
                        st.session_state.last_image = np.array(image)
                        st.session_state.last_heatmap = heatmap
                        
                        # Record metrics
                        metrics_collector.record_prediction(
                            prediction, 
                            prediction.processing_time_ms
                        )
                        
                    except Exception as e:
                        st.error(f"Prediction failed: {e}")
                        metrics_collector.record_error("prediction_error", str(e))
    
    with col2:
        st.subheader("📋 System Status")
        status = orchestrator.get_status()
        
        if status["ready"]:
            st.success("✅ System Ready")
        else:
            st.error("❌ System Not Ready")
        
        st.json({
            "Model Loaded": status["model_loaded"],
            "Explainability": status["explainability_available"],
            "Performance": status["performance"],
        })
    
    # Display results if available
    if hasattr(st.session_state, "last_prediction"):
        st.markdown("---")
        
        # Prediction result
        display_prediction_result(st.session_state.last_prediction)
        
        # Heatmap if available
        if hasattr(st.session_state, "last_heatmap") and st.session_state.last_heatmap is not None:
            display_heatmap(st.session_state.last_image, st.session_state.last_heatmap)
        
        # Feedback interface
        display_feedback_interface(
            st.session_state.last_prediction,
            st.session_state.last_image,
            feedback_handler,
            metrics_collector,
        )
        
        # Tips and CO2 estimation
        display_tips_and_co2(
            st.session_state.last_prediction,
            tips_provider,
            co2_provider,
        )


def dashboard_page(services: dict[str, Any]) -> None:
    """Dashboard with metrics and FL status."""
    st.title("📊 FreshLens Dashboard")
    
    metrics_collector = services["metrics_collector"]
    fl_coordinator = services["fl_coordinator"]
    
    display_dashboard(metrics_collector, fl_coordinator)


def settings_page(services: dict[str, Any]) -> None:
    """Settings and privacy configuration."""
    st.title("⚙️ Settings")
    
    settings_store = services["settings_store"]
    
    # Privacy settings
    st.subheader("🔒 Privacy Settings")
    display_privacy_settings(settings_store)
    
    # General settings
    st.subheader("🎛️ General Settings")
    
    current_settings = settings_store.get_settings()
    
    col1, col2 = st.columns(2)
    
    with col1:
        heatmap_enabled = st.checkbox(
            "Enable explanation heatmaps",
            value=current_settings.get("heatmap_enabled", True),
            help="Generate visual explanations for predictions"
        )
        
        auto_feedback = st.checkbox(
            "Auto-submit positive feedback",
            value=current_settings.get("auto_feedback", False),
            help="Automatically confirm predictions you don't correct"
        )
    
    with col2:
        theme = st.selectbox(
            "Theme",
            ["light", "dark"],
            index=0 if current_settings.get("theme", "light") == "light" else 1
        )
        
        language = st.selectbox(
            "Language",
            ["en", "de"],
            index=0 if current_settings.get("language", "en") == "en" else 1
        )
    
    if st.button("Save Settings"):
        settings_store.update_settings({
            "heatmap_enabled": heatmap_enabled,
            "auto_feedback": auto_feedback,
            "theme": theme,
            "language": language,
        })
        st.success("Settings saved!")
        st.rerun()
    
    # System information
    st.subheader("🔧 System Information")
    config = get_config()
    
    st.json({
        "Version": config.version,
        "Model Path": config.model_path,
        "FL Endpoint": config.fl_endpoint,
        "Cache Directory": str(config.get_cache_dir()),
        "Debug Mode": config.debug,
    })


def about_page() -> None:
    """About page with project information."""
    st.title("ℹ️ About FreshLens")
    
    st.markdown("""
    ## 🥬 FreshLens - Federated Food Freshness Detection
    
    FreshLens is a privacy-first AI system that helps you determine the freshness of food items
    through a simple photo. Using federated learning, the system improves over time while
    keeping your data completely private.
    
    ### ✨ Key Features
    
    - **🔍 Instant Analysis**: Get freshness results in under 3 seconds
    - **🔒 Privacy-First**: Your photos never leave your device
    - **🤝 Collaborative Learning**: Improve the model through federated learning
    - **📊 Explainable AI**: Understand why the AI made its decision
    - **🌱 Sustainability**: Reduce food waste with better freshness detection
    
    ### 🏗️ Architecture
    
    FreshLens uses a strict layered architecture:
    - **UI Layer**: Streamlit-based web interface
    - **Logic Layer**: Inference orchestration and feedback handling
    - **Service Layer**: ONNX Runtime, Flower FL, and explainability services
    - **Data Layer**: Local caching and privacy-preserving storage
    
    ### 🔬 Technology Stack
    
    - **ML Framework**: PyTorch + ONNX Runtime
    - **Federated Learning**: Flower (FLwr)
    - **Explainability**: Grad-CAM
    - **UI**: Streamlit
    - **Deployment**: Docker + Docker Compose
    
    ### 📈 Impact
    
    By helping users make better decisions about food freshness, FreshLens contributes to:
    - Reduced food waste
    - Lower CO₂ emissions
    - Cost savings for households
    - Better food safety awareness
    
    ### 🤝 Open Source
    
    FreshLens is open source and welcomes contributions. The system is designed to be
    easily extensible and deployable in various environments.
    
    ---
    
    **Version**: 0.1.0 | **License**: MIT | **Privacy**: Your data stays on your device
    """)


if __name__ == "__main__":
    main()