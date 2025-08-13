"""Demo dashboard for FreshLens federated learning visualization."""

import asyncio
import json
import random
import time
from datetime import datetime, timedelta
from typing import Any, Dict, List

import httpx
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="FreshLens FL Demo Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Configuration
FL_AGGREGATOR_URL = "http://aggregator:8080"
REFRESH_INTERVAL = 5  # seconds


def fetch_fl_metrics() -> Dict[str, Any]:
    """Fetch metrics from FL aggregator."""
    try:
        with httpx.Client(timeout=5.0) as client:
            response = client.get(f"{FL_AGGREGATOR_URL}/fl/metrics")
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def fetch_aggregator_status() -> Dict[str, Any]:
    """Fetch aggregator status."""
    try:
        with httpx.Client(timeout=5.0) as client:
            response = client.get(f"{FL_AGGREGATOR_URL}/fl/status")
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def generate_mock_data() -> Dict[str, Any]:
    """Generate mock data for demo when aggregator is not available."""
    current_time = datetime.now()
    
    # Generate mock round data
    rounds = []
    base_accuracy = 0.75
    
    for i in range(1, 11):
        # Simulate improving accuracy over rounds
        accuracy = base_accuracy + (i * 0.02) + random.uniform(-0.05, 0.05)
        accuracy = max(0.6, min(0.95, accuracy))  # Clamp between 60% and 95%
        
        rounds.append({
            "round": i,
            "accuracy": accuracy,
            "participants": random.randint(3, 8),
            "duration_ms": random.randint(2000, 8000),
            "timestamp": (current_time - timedelta(minutes=i*5)).isoformat(),
        })
    
    return {
        "aggregator": {
            "current_round": 10,
            "active_rounds": [10],
            "total_clients": 12,
            "completed_rounds": 9,
        },
        "configuration": {
            "min_clients": 2,
            "target_clients": 5,
            "max_wait_time": 30,
        },
        "metrics": {
            "latest_round": 9,
            "total_rounds": 9,
            "total_clients": 12,
            "active_clients": 7,
            "latest_metrics": {
                "global_accuracy": rounds[-1]["accuracy"],
                "total_participants": rounds[-1]["participants"],
                "total_samples": random.randint(50, 200),
            }
        },
        "rounds": rounds,
    }


def create_accuracy_chart(rounds_data: List[Dict[str, Any]]) -> go.Figure:
    """Create accuracy improvement chart."""
    if not rounds_data:
        return go.Figure()
    
    df = pd.DataFrame(rounds_data)
    
    fig = px.line(
        df, 
        x="round", 
        y="accuracy",
        title="Model Accuracy Improvement Over FL Rounds",
        labels={"accuracy": "Accuracy", "round": "FL Round"},
        markers=True,
    )
    
    fig.update_layout(
        yaxis=dict(range=[0.5, 1.0], tickformat=".1%"),
        xaxis=dict(title="Federated Learning Round"),
        showlegend=False,
    )
    
    # Add target line
    fig.add_hline(
        y=0.8, 
        line_dash="dash", 
        line_color="red",
        annotation_text="Target: 80%"
    )
    
    return fig


def create_participation_chart(rounds_data: List[Dict[str, Any]]) -> go.Figure:
    """Create client participation chart."""
    if not rounds_data:
        return go.Figure()
    
    df = pd.DataFrame(rounds_data)
    
    fig = px.bar(
        df,
        x="round",
        y="participants",
        title="Client Participation per Round",
        labels={"participants": "Number of Clients", "round": "FL Round"},
    )
    
    fig.update_layout(
        yaxis=dict(title="Number of Participating Clients"),
        xaxis=dict(title="Federated Learning Round"),
        showlegend=False,
    )
    
    return fig


def create_performance_chart(rounds_data: List[Dict[str, Any]]) -> go.Figure:
    """Create round performance chart."""
    if not rounds_data:
        return go.Figure()
    
    df = pd.DataFrame(rounds_data)
    df["duration_s"] = df["duration_ms"] / 1000
    
    fig = px.scatter(
        df,
        x="participants",
        y="duration_s",
        size="accuracy",
        title="Round Performance: Duration vs Participants",
        labels={
            "participants": "Number of Participants",
            "duration_s": "Round Duration (seconds)",
            "accuracy": "Accuracy"
        },
        hover_data=["round", "accuracy"],
    )
    
    fig.update_layout(
        yaxis=dict(title="Round Duration (seconds)"),
        xaxis=dict(title="Number of Participants"),
    )
    
    # Add target line for 10-second rounds
    fig.add_hline(
        y=10,
        line_dash="dash",
        line_color="red",
        annotation_text="Target: 10s"
    )
    
    return fig


def main():
    """Main dashboard application."""
    st.title("📊 FreshLens Federated Learning Demo Dashboard")
    st.markdown("*Real-time visualization of federated learning progress*")
    
    # Sidebar controls
    st.sidebar.title("🎛️ Dashboard Controls")
    
    auto_refresh = st.sidebar.checkbox("Auto-refresh", value=True)
    refresh_interval = st.sidebar.slider("Refresh interval (seconds)", 1, 30, REFRESH_INTERVAL)
    
    if st.sidebar.button("🔄 Refresh Now") or auto_refresh:
        st.rerun()
    
    # Fetch data
    with st.spinner("Fetching FL metrics..."):
        fl_metrics = fetch_fl_metrics()
        aggregator_status = fetch_aggregator_status()
    
    # Use mock data if aggregator is not available
    if "error" in fl_metrics or "error" in aggregator_status:
        st.warning("⚠️ FL Aggregator not available. Showing mock demo data.")
        demo_data = generate_mock_data()
        fl_metrics = demo_data["metrics"]
        aggregator_status = demo_data
        rounds_data = demo_data["rounds"]
    else:
        # In a real implementation, we'd fetch historical round data
        rounds_data = generate_mock_data()["rounds"]  # Mock for demo
    
    # Status overview
    st.subheader("🔄 Federated Learning Status")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        current_round = aggregator_status.get("aggregator", {}).get("current_round", 0)
        st.metric("Current Round", current_round)
    
    with col2:
        total_clients = fl_metrics.get("total_clients", 0)
        st.metric("Total Clients", total_clients)
    
    with col3:
        active_clients = fl_metrics.get("active_clients", 0)
        st.metric("Active Clients", active_clients)
    
    with col4:
        latest_accuracy = fl_metrics.get("latest_metrics", {}).get("global_accuracy", 0)
        st.metric("Latest Accuracy", f"{latest_accuracy:.1%}")
    
    # Configuration info
    st.subheader("⚙️ Configuration")
    config = aggregator_status.get("configuration", {})
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info(f"**Min Clients**: {config.get('min_clients', 'N/A')}")
    with col2:
        st.info(f"**Target Clients**: {config.get('target_clients', 'N/A')}")
    with col3:
        st.info(f"**Max Wait Time**: {config.get('max_wait_time', 'N/A')}s")
    
    # Charts
    st.subheader("📈 Performance Metrics")
    
    # Accuracy improvement chart
    accuracy_chart = create_accuracy_chart(rounds_data)
    st.plotly_chart(accuracy_chart, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Participation chart
        participation_chart = create_participation_chart(rounds_data)
        st.plotly_chart(participation_chart, use_container_width=True)
    
    with col2:
        # Performance chart
        performance_chart = create_performance_chart(rounds_data)
        st.plotly_chart(performance_chart, use_container_width=True)
    
    # Recent rounds table
    st.subheader("📋 Recent Rounds")
    if rounds_data:
        df = pd.DataFrame(rounds_data[-5:])  # Last 5 rounds
        df["accuracy"] = df["accuracy"].apply(lambda x: f"{x:.1%}")
        df["duration_s"] = (df["duration_ms"] / 1000).round(1)
        
        display_df = df[["round", "accuracy", "participants", "duration_s"]].rename(columns={
            "round": "Round",
            "accuracy": "Accuracy",
            "participants": "Participants",
            "duration_s": "Duration (s)"
        })
        
        st.dataframe(display_df, use_container_width=True)
    else:
        st.info("No round data available yet.")
    
    # System information
    with st.expander("🔧 System Information"):
        st.json({
            "FL Metrics": fl_metrics,
            "Aggregator Status": aggregator_status,
            "Last Updated": datetime.now().isoformat(),
        })
    
    # Auto-refresh
    if auto_refresh:
        time.sleep(refresh_interval)
        st.rerun()


if __name__ == "__main__":
    main()