"""UI components for FreshLens Streamlit application."""

import asyncio
from datetime import datetime
from typing import Any

import numpy as np
import streamlit as st
from PIL import Image

from freshlens.data.models import FoodClass, PredictionResult
from freshlens.logic.feedback_handler import FeedbackHandler
from freshlens.logic.fl_coordinator import FLCoordinator
from freshlens.logic.metrics_collector import MetricsCollector


def display_prediction_result(prediction: PredictionResult) -> None:
    """Display prediction result with color coding."""
    st.subheader("🎯 Freshness Analysis Result")
    
    # Color mapping for freshness states
    color_map = {
        FoodClass.FRESH: "🟢",
        FoodClass.BORDERLINE: "🟡", 
        FoodClass.SPOILED: "🔴",
    }
    
    status_color = {
        FoodClass.FRESH: "success",
        FoodClass.BORDERLINE: "warning",
        FoodClass.SPOILED: "error",
    }
    
    # Main result display
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        icon = color_map[prediction.label]
        label_text = prediction.label.value.title()
        
        if prediction.label == FoodClass.FRESH:
            st.success(f"{icon} **{label_text}** - Safe to eat!")
        elif prediction.label == FoodClass.BORDERLINE:
            st.warning(f"{icon} **{label_text}** - Use soon or cook thoroughly")
        else:
            st.error(f"{icon} **{label_text}** - Do not consume")
    
    with col2:
        st.metric(
            "Confidence",
            f"{prediction.confidence:.1%}",
            help="How confident the AI is in this prediction"
        )
    
    with col3:
        st.metric(
            "Processing Time",
            f"{prediction.processing_time_ms}ms",
            help="Time taken for analysis"
        )
    
    # Additional details
    with st.expander("📋 Detailed Information"):
        st.json({
            "Label": prediction.label.value,
            "Confidence Score": f"{prediction.confidence:.4f}",
            "Processing Time": f"{prediction.processing_time_ms}ms",
            "Model Version": prediction.model_version,
            "Timestamp": prediction.timestamp.isoformat(),
        })


def display_heatmap(original_image: np.ndarray, heatmap: np.ndarray) -> None:
    """Display explanation heatmap overlay."""
    st.subheader("🔍 AI Explanation Heatmap")
    st.markdown("*Areas highlighted in red/yellow influenced the AI's decision*")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Original Image**")
        st.image(original_image, use_column_width=True)
    
    with col2:
        st.markdown("**Explanation Heatmap**")
        # Convert heatmap to displayable format
        heatmap_display = (heatmap * 255).astype(np.uint8)
        st.image(heatmap_display, use_column_width=True)
    
    st.info(
        "💡 **How to read the heatmap**: Warmer colors (red/yellow) show areas that "
        "most influenced the AI's decision. Cooler colors (blue/green) had less impact."
    )


def display_feedback_interface(
    prediction: PredictionResult,
    image_tensor: np.ndarray,
    feedback_handler: FeedbackHandler,
    metrics_collector: MetricsCollector,
) -> None:
    """Display feedback collection interface."""
    st.subheader("💬 Help Improve the AI")
    st.markdown("Your feedback helps the system learn and improve!")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("**Was this prediction correct?**")
        
        if st.button("✅ Correct", type="primary"):
            feedback_handler.add_feedback(
                image_tensor=image_tensor,
                prediction=prediction,
                user_feedback="correct"
            )
            metrics_collector.record_feedback(
                is_correction=False,
                original_label=prediction.label.value,
                correct_label=prediction.label.value
            )
            st.success("Thank you for your feedback!")
            st.rerun()
        
        if st.button("❌ Incorrect"):
            st.session_state.show_correction = True
    
    with col2:
        if st.session_state.get("show_correction", False):
            st.markdown("**What should the correct classification be?**")
            
            correct_label = st.selectbox(
                "Correct classification:",
                ["fresh", "borderline", "spoiled"],
                key="correction_select"
            )
            
            col_submit, col_cancel = st.columns(2)
            
            with col_submit:
                if st.button("Submit Correction"):
                    feedback_handler.add_feedback(
                        image_tensor=image_tensor,
                        prediction=prediction,
                        user_feedback="incorrect",
                        corrected_label=correct_label
                    )
                    metrics_collector.record_feedback(
                        is_correction=True,
                        original_label=prediction.label.value,
                        correct_label=correct_label
                    )
                    st.success("Correction submitted! The AI will learn from this.")
                    st.session_state.show_correction = False
                    st.rerun()
            
            with col_cancel:
                if st.button("Cancel"):
                    st.session_state.show_correction = False
                    st.rerun()
    
    # Feedback statistics
    feedback_stats = feedback_handler.get_feedback_stats()
    if feedback_stats.get("total_samples", 0) > 0:
        st.markdown("---")
        st.markdown("**Your Contribution**")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Feedback", feedback_stats["total_samples"])
        with col2:
            st.metric("Corrections", feedback_stats["corrections"])
        with col3:
            st.metric("Local Accuracy", f"{feedback_stats['accuracy']:.1%}")


def display_tips_and_co2(
    prediction: PredictionResult,
    tips_provider: Any,
    co2_provider: Any,
) -> None:
    """Display storage tips and CO2 impact estimation."""
    st.subheader("💡 Smart Recommendations")
    
    # Get tips based on prediction
    tips = tips_provider.get_tips(prediction.label, prediction.label.value)
    co2_data = co2_provider.estimate_co2_savings(prediction.label)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🥬 Storage & Usage Tips**")
        
        if tips:
            for tip in tips[:4]:  # Show max 4 tips
                st.markdown(f"• {tip}")
        else:
            st.markdown("No specific tips available.")
    
    with col2:
        st.markdown("**🌱 Environmental Impact**")
        
        if prediction.label != FoodClass.SPOILED:
            st.success(f"🎉 By using this food, you could save:")
            st.markdown(f"• **{co2_data['co2_saved_g']:.1f}g** CO₂ emissions")
            st.markdown(f"• Equivalent to **{co2_data['equivalent_car_km']:.1f}km** of car travel")
        else:
            st.info("💚 Consider composting to reduce waste impact")


def display_privacy_settings(settings_store: Any) -> None:
    """Display privacy settings interface."""
    privacy_settings = settings_store.get_privacy_settings()
    
    st.markdown("""
    **🔒 Your Privacy is Protected**
    
    FreshLens is designed with privacy-by-design principles:
    - Your photos never leave your device
    - Only anonymous model updates are shared (if you opt-in)
    - No personal data is collected or stored
    """)
    
    # Federated Learning opt-in
    fl_opt_in = st.checkbox(
        "🤝 Participate in Federated Learning",
        value=privacy_settings.get("fl_opt_in", False),
        help="Help improve the AI by sharing anonymous model updates (no images or personal data)"
    )
    
    if fl_opt_in != privacy_settings.get("fl_opt_in", False):
        if st.button("Update Privacy Settings"):
            settings_store.update_privacy_settings({"fl_opt_in": fl_opt_in})
            st.success("Privacy settings updated!")
            st.rerun()
    
    # Show consent information
    if privacy_settings.get("consent_timestamp"):
        consent_time = datetime.fromisoformat(privacy_settings["consent_timestamp"])
        st.info(f"✅ FL consent given on: {consent_time.strftime('%Y-%m-%d %H:%M')}")
    
    # Privacy status summary
    with st.expander("📋 Privacy Status Summary"):
        st.json({
            "Federated Learning": "Enabled" if fl_opt_in else "Disabled",
            "Data Sharing": "None - all data stays local",
            "Image Storage": "Temporary processing only",
            "Personal Data": "None collected",
            "Consent Timestamp": privacy_settings.get("consent_timestamp", "Not provided"),
        })


def display_dashboard(
    metrics_collector: MetricsCollector,
    fl_coordinator: FLCoordinator,
) -> None:
    """Display comprehensive dashboard."""
    # Get dashboard data
    dashboard_data = metrics_collector.get_dashboard_data()
    fl_metrics = fl_coordinator.get_metrics()
    
    # Performance metrics
    st.subheader("⚡ Performance Metrics")
    
    perf_data = dashboard_data.get("performance", {})
    if perf_data.get("total_predictions", 0) > 0:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Total Predictions",
                perf_data["total_predictions"]
            )
        
        with col2:
            inference_stats = perf_data.get("inference_stats", {})
            st.metric(
                "Avg Response Time",
                f"{inference_stats.get('avg_ms', 0):.0f}ms"
            )
        
        with col3:
            st.metric(
                "95th Percentile",
                f"{inference_stats.get('p95_ms', 0):.0f}ms"
            )
        
        with col4:
            target_compliance = perf_data.get("target_compliance", {})
            st.metric(
                "Target Compliance",
                f"{target_compliance.get('compliance_rate', 0):.1%}"
            )
        
        # Performance chart
        if inference_stats.get("count", 0) > 0:
            st.markdown("**Response Time Distribution**")
            chart_data = {
                "Metric": ["Average", "P50", "P95", "P99", "Target"],
                "Time (ms)": [
                    inference_stats.get("avg_ms", 0),
                    inference_stats.get("p50_ms", 0),
                    inference_stats.get("p95_ms", 0),
                    inference_stats.get("p99_ms", 0),
                    target_compliance.get("target_ms", 3000),
                ]
            }
            st.bar_chart(chart_data, x="Metric", y="Time (ms)")
    else:
        st.info("No performance data available yet. Make some predictions to see metrics!")
    
    # Accuracy metrics
    st.subheader("🎯 Accuracy Metrics")
    
    accuracy_data = dashboard_data.get("accuracy", {})
    if accuracy_data.get("total_feedback", 0) > 0:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Overall Accuracy",
                f"{accuracy_data.get('overall_accuracy', 0):.1%}"
            )
        
        with col2:
            st.metric(
                "Total Feedback",
                accuracy_data.get("total_feedback", 0)
            )
        
        with col3:
            st.metric(
                "Corrections",
                accuracy_data.get("corrections", 0)
            )
        
        # Label-wise accuracy
        label_accuracy = accuracy_data.get("label_accuracy", {})
        if label_accuracy:
            st.markdown("**Accuracy by Food State**")
            for label, stats in label_accuracy.items():
                st.markdown(f"• **{label.title()}**: {stats['accuracy']:.1%} ({stats['total_feedback']} samples)")
    else:
        st.info("No accuracy data available yet. Provide feedback to see accuracy metrics!")
    
    # Federated Learning status
    st.subheader("🤝 Federated Learning Status")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        status = "🟢 Active" if fl_metrics.get("participation_enabled") else "🔴 Disabled"
        st.markdown(f"**Status**: {status}")
    
    with col2:
        st.metric(
            "Current Round",
            fl_metrics.get("current_round", 0)
        )
    
    with col3:
        connected = "✅" if fl_metrics.get("client_connected") else "❌"
        st.markdown(f"**Connected**: {connected}")
    
    # FL metrics
    fl_data = dashboard_data.get("federated_learning", {})
    if fl_data.get("rounds_completed", 0) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(
                "Rounds Completed",
                fl_data.get("rounds_completed", 0)
            )
        
        with col2:
            st.metric(
                "Avg Round Duration",
                f"{fl_data.get('avg_duration_ms', 0):.0f}ms"
            )
    
    # System information
    st.subheader("🔧 System Information")
    
    system_data = dashboard_data.get("system", {})
    uptime_hours = system_data.get("uptime_seconds", 0) / 3600
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Uptime", f"{uptime_hours:.1f}h")
    
    with col2:
        st.metric("Total Errors", system_data.get("total_errors", 0))
    
    with col3:
        st.metric("Recent Predictions", system_data.get("recent_predictions", 0))
    
    # Auto-refresh
    if st.button("🔄 Refresh Dashboard"):
        st.rerun()