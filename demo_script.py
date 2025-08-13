#!/usr/bin/env python3
"""
FreshLens Demo Script

This script demonstrates the complete FreshLens system including:
1. Local inference
2. Federated learning simulation
3. Privacy-preserving model updates
4. Real-time dashboard

Usage:
    python demo_script.py --mode [quick|full|presentation]
"""

import argparse
import asyncio
import subprocess
import sys
import time
from pathlib import Path
from typing import List

import requests
from loguru import logger


class FreshLensDemo:
    """FreshLens demonstration orchestrator."""

    def __init__(self):
        """Initialize demo."""
        self.base_dir = Path(__file__).parent
        self.services_started = []
        
    def check_dependencies(self) -> bool:
        """Check if required dependencies are available."""
        logger.info("Checking dependencies...")
        
        required_commands = ["docker", "docker-compose", "python"]
        
        for cmd in required_commands:
            if subprocess.run(["which", cmd], capture_output=True).returncode != 0:
                logger.error(f"Required command not found: {cmd}")
                return False
        
        logger.info("✅ All dependencies available")
        return True

    def start_services(self, mode: str = "quick") -> bool:
        """Start FreshLens services."""
        logger.info(f"Starting FreshLens services in {mode} mode...")
        
        try:
            if mode == "quick":
                # Start minimal services
                cmd = ["docker-compose", "up", "-d", "client", "aggregator", "registry"]
            elif mode == "full":
                # Start all services including demo dashboard
                cmd = ["docker-compose", "--profile", "demo", "up", "-d"]
            else:  # presentation
                # Start with multiple clients for demo
                cmd = ["docker-compose", "--profile", "demo", "up", "-d", "--scale", "client=3"]
            
            result = subprocess.run(cmd, cwd=self.base_dir, capture_output=True, text=True)
            
            if result.returncode != 0:
                logger.error(f"Failed to start services: {result.stderr}")
                return False
            
            logger.info("✅ Services started successfully")
            self.services_started = ["docker-compose"]
            
            # Wait for services to be ready
            self.wait_for_services()
            
            return True
            
        except Exception as e:
            logger.error(f"Error starting services: {e}")
            return False

    def wait_for_services(self, timeout: int = 60) -> None:
        """Wait for services to be ready."""
        logger.info("Waiting for services to be ready...")
        
        services = [
            ("FreshLens Client", "http://localhost:8501"),
            ("FL Aggregator", "http://localhost:8080/health"),
            ("Model Registry", "http://localhost:9000/minio/health/live"),
        ]
        
        start_time = time.time()
        
        for service_name, url in services:
            logger.info(f"Checking {service_name}...")
            
            while time.time() - start_time < timeout:
                try:
                    response = requests.get(url, timeout=5)
                    if response.status_code == 200:
                        logger.info(f"✅ {service_name} is ready")
                        break
                except requests.RequestException:
                    pass
                
                time.sleep(2)
            else:
                logger.warning(f"⚠️ {service_name} may not be ready")

    def run_quick_demo(self) -> None:
        """Run quick demonstration."""
        logger.info("🚀 Running Quick Demo")
        
        print("\n" + "="*60)
        print("🥬 FreshLens Quick Demo")
        print("="*60)
        
        print("\n📋 Demo Overview:")
        print("1. ✅ Services started (Client, Aggregator, Registry)")
        print("2. 🔍 Web interface available at: http://localhost:8501")
        print("3. 📊 FL Aggregator API at: http://localhost:8080")
        print("4. 💾 Model Registry at: http://localhost:9000")
        
        print("\n🎯 Try these features:")
        print("• Upload a food image for freshness detection")
        print("• Provide feedback to improve the AI")
        print("• Check the dashboard for FL metrics")
        print("• Explore privacy settings")
        
        print("\n🔗 Access Points:")
        print("• Main App: http://localhost:8501")
        print("• API Docs: http://localhost:8080/docs")
        print("• Registry UI: http://localhost:9001")
        
        input("\nPress Enter to continue or Ctrl+C to stop...")

    def run_full_demo(self) -> None:
        """Run full demonstration with simulated clients."""
        logger.info("🚀 Running Full Demo")
        
        print("\n" + "="*60)
        print("🥬 FreshLens Full Demo")
        print("="*60)
        
        print("\n📋 Demo includes:")
        print("1. ✅ All services (Client, Aggregator, Registry, Dashboard)")
        print("2. 🤖 Simulated FL clients")
        print("3. 📊 Real-time metrics dashboard")
        print("4. 🔄 Live federated learning rounds")
        
        print("\n🔗 Access Points:")
        print("• Main App: http://localhost:8501")
        print("• Demo Dashboard: http://localhost:8502")
        print("• FL Aggregator: http://localhost:8080")
        print("• Model Registry: http://localhost:9000")
        
        # Start client simulation
        print("\n🤖 Starting simulated FL clients...")
        self.start_client_simulation()
        
        input("\nPress Enter to continue or Ctrl+C to stop...")

    def run_presentation_demo(self) -> None:
        """Run presentation-ready demonstration."""
        logger.info("🚀 Running Presentation Demo")
        
        print("\n" + "="*70)
        print("🥬 FreshLens - Federated Food Freshness Detection")
        print("   Presentation Demo")
        print("="*70)
        
        print("\n🎯 Key Features Demonstrated:")
        print("• 🔍 Privacy-first food freshness detection")
        print("• 🤝 Federated learning without data sharing")
        print("• 📊 Real-time explainable AI")
        print("• 🌱 Sustainability impact tracking")
        
        print("\n🏗️ Architecture Highlights:")
        print("• Strict layered architecture (UI/Logic/Service/Data)")
        print("• ONNX Runtime for edge inference")
        print("• Flower framework for federated learning")
        print("• Privacy-by-design principles")
        
        print("\n📊 Live Demo Components:")
        print("• Multiple simulated clients participating in FL")
        print("• Real-time accuracy improvements")
        print("• Privacy-preserving model updates")
        print("• Interactive dashboard with metrics")
        
        print("\n🔗 Demo Access:")
        print("• 🥬 Main Application: http://localhost:8501")
        print("• 📊 FL Dashboard: http://localhost:8502")
        print("• 🔧 API Documentation: http://localhost:8080/docs")
        
        # Start enhanced simulation
        print("\n🤖 Starting enhanced FL simulation...")
        self.start_client_simulation(num_clients=5, duration=30)
        
        print("\n🎬 Demo is now running!")
        print("💡 Tip: Open the dashboard to see live FL metrics")
        
        input("\nPress Enter when presentation is complete...")

    def start_client_simulation(self, num_clients: int = 3, duration: int = 10) -> None:
        """Start simulated FL clients."""
        try:
            cmd = [
                sys.executable, 
                "demo/simulate_clients.py",
                "--clients", str(num_clients),
                "--duration", str(duration),
                "--aggregator", "http://localhost:8080"
            ]
            
            # Start simulation in background
            subprocess.Popen(cmd, cwd=self.base_dir)
            logger.info(f"Started {num_clients} simulated clients for {duration} minutes")
            
        except Exception as e:
            logger.error(f"Failed to start client simulation: {e}")

    def cleanup(self) -> None:
        """Clean up demo resources."""
        logger.info("Cleaning up demo resources...")
        
        if "docker-compose" in self.services_started:
            try:
                subprocess.run(
                    ["docker-compose", "down", "-v"],
                    cwd=self.base_dir,
                    capture_output=True
                )
                logger.info("✅ Docker services stopped")
            except Exception as e:
                logger.error(f"Error stopping services: {e}")

    def show_system_info(self) -> None:
        """Show system information."""
        print("\n" + "="*50)
        print("🔧 System Information")
        print("="*50)
        
        # Check Python version
        print(f"Python: {sys.version}")
        
        # Check Docker
        try:
            result = subprocess.run(["docker", "--version"], capture_output=True, text=True)
            print(f"Docker: {result.stdout.strip()}")
        except:
            print("Docker: Not available")
        
        # Check available ports
        import socket
        ports_to_check = [8501, 8080, 9000, 8502]
        print("\nPort availability:")
        
        for port in ports_to_check:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex(('localhost', port))
            status = "🔴 In use" if result == 0 else "🟢 Available"
            print(f"  Port {port}: {status}")
            sock.close()


def main():
    """Main demo entry point."""
    parser = argparse.ArgumentParser(description="FreshLens Demo Script")
    parser.add_argument(
        "--mode",
        choices=["quick", "full", "presentation"],
        default="quick",
        help="Demo mode to run"
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="Show system information and exit"
    )
    parser.add_argument(
        "--cleanup",
        action="store_true",
        help="Clean up demo resources and exit"
    )
    
    args = parser.parse_args()
    
    # Configure logging
    logger.remove()
    logger.add(sys.stdout, level="INFO", format="<green>{time:HH:mm:ss}</green> | <level>{message}</level>")
    
    demo = FreshLensDemo()
    
    try:
        if args.info:
            demo.show_system_info()
            return
        
        if args.cleanup:
            demo.cleanup()
            return
        
        # Check dependencies
        if not demo.check_dependencies():
            logger.error("❌ Dependency check failed")
            sys.exit(1)
        
        # Start services
        if not demo.start_services(args.mode):
            logger.error("❌ Failed to start services")
            sys.exit(1)
        
        # Run demo based on mode
        if args.mode == "quick":
            demo.run_quick_demo()
        elif args.mode == "full":
            demo.run_full_demo()
        elif args.mode == "presentation":
            demo.run_presentation_demo()
        
    except KeyboardInterrupt:
        logger.info("\n🛑 Demo interrupted by user")
    except Exception as e:
        logger.error(f"❌ Demo failed: {e}")
        sys.exit(1)
    finally:
        demo.cleanup()
        logger.info("👋 Demo completed")


if __name__ == "__main__":
    main()