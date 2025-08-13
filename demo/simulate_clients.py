"""Simulate multiple FL clients for demonstration."""

import asyncio
import json
import random
import time
from datetime import datetime
from pathlib import Path
from typing import List

import httpx
import numpy as np
from loguru import logger

from freshlens.data.models import FeedbackSample, FoodClass
from freshlens.services.flower_client import FlowerFLClient


class SimulatedClient:
    """Simulated FL client for demonstration."""

    def __init__(self, client_id: str, aggregator_url: str = "http://localhost:8080"):
        """Initialize simulated client."""
        self.client_id = client_id
        self.aggregator_url = aggregator_url
        self.fl_client = FlowerFLClient(client_id)
        self.feedback_samples: List[FeedbackSample] = []
        
        logger.info(f"Simulated client {client_id} initialized")

    def generate_feedback_samples(self, num_samples: int = 5) -> None:
        """Generate synthetic feedback samples."""
        self.feedback_samples.clear()
        
        for i in range(num_samples):
            # Generate random image tensor (preprocessed)
            image_tensor = np.random.rand(224, 224, 3).astype(np.float32)
            
            # Random prediction and correction
            predicted_label = random.choice(list(FoodClass))
            
            # 80% chance prediction is correct, 20% chance it needs correction
            if random.random() < 0.8:
                correct_label = predicted_label
            else:
                correct_label = random.choice([c for c in FoodClass if c != predicted_label])
            
            confidence = random.uniform(0.6, 0.95)
            
            sample = FeedbackSample(
                image_tensor=image_tensor,
                predicted_label=predicted_label,
                correct_label=correct_label,
                confidence=confidence,
                timestamp=datetime.now(),
            )
            
            self.feedback_samples.append(sample)
        
        logger.info(f"Client {self.client_id} generated {num_samples} feedback samples")

    async def participate_in_round(self) -> bool:
        """Participate in a federated learning round."""
        try:
            # Generate some feedback if we don't have any
            if len(self.feedback_samples) < 2:
                self.generate_feedback_samples(random.randint(3, 8))
            
            # Perform local training
            model_delta = self.fl_client.train_local(self.feedback_samples)
            
            # Get current round info
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.aggregator_url}/fl/round")
                if response.status_code != 200:
                    logger.error(f"Failed to get round info: {response.status_code}")
                    return False
                
                round_info = response.json()
                current_round = round_info["current_round"]
            
            # Send update
            metrics = {
                "accuracy": 1.0 - (sum(1 for s in self.feedback_samples if s.is_correction()) / len(self.feedback_samples)),
                "num_samples": len(self.feedback_samples),
                "client_type": "simulated",
            }
            
            self.fl_client.send_update(model_delta, current_round, metrics)
            
            # Clear feedback samples after successful update
            self.feedback_samples.clear()
            
            logger.info(f"Client {self.client_id} participated in round {current_round}")
            return True
            
        except Exception as e:
            logger.error(f"Client {self.client_id} failed to participate: {e}")
            return False

    async def run_simulation(self, duration_minutes: int = 10) -> None:
        """Run client simulation for specified duration."""
        logger.info(f"Starting simulation for client {self.client_id} ({duration_minutes} minutes)")
        
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        while time.time() < end_time:
            try:
                # Participate in round with some probability
                if random.random() < 0.7:  # 70% chance to participate
                    await self.participate_in_round()
                
                # Wait before next potential participation
                await asyncio.sleep(random.uniform(30, 90))  # 30-90 seconds
                
            except KeyboardInterrupt:
                logger.info(f"Client {self.client_id} simulation interrupted")
                break
            except Exception as e:
                logger.error(f"Client {self.client_id} simulation error: {e}")
                await asyncio.sleep(60)  # Wait longer on error
        
        logger.info(f"Client {self.client_id} simulation completed")


async def run_multi_client_simulation(
    num_clients: int = 5,
    duration_minutes: int = 10,
    aggregator_url: str = "http://localhost:8080"
) -> None:
    """Run simulation with multiple clients."""
    logger.info(f"Starting multi-client simulation: {num_clients} clients for {duration_minutes} minutes")
    
    # Create simulated clients
    clients = []
    for i in range(num_clients):
        client_id = f"sim_client_{i+1:02d}"
        client = SimulatedClient(client_id, aggregator_url)
        clients.append(client)
    
    # Run all clients concurrently
    tasks = []
    for client in clients:
        task = asyncio.create_task(client.run_simulation(duration_minutes))
        tasks.append(task)
    
    try:
        await asyncio.gather(*tasks)
    except KeyboardInterrupt:
        logger.info("Multi-client simulation interrupted")
        # Cancel all tasks
        for task in tasks:
            task.cancel()
        
        # Wait for tasks to complete cancellation
        await asyncio.gather(*tasks, return_exceptions=True)
    
    logger.info("Multi-client simulation completed")


def main():
    """Main simulation entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Simulate FL clients for FreshLens demo")
    parser.add_argument("--clients", type=int, default=5, help="Number of simulated clients")
    parser.add_argument("--duration", type=int, default=10, help="Simulation duration in minutes")
    parser.add_argument("--aggregator", default="http://localhost:8080", help="FL aggregator URL")
    
    args = parser.parse_args()
    
    # Configure logging
    logger.add("simulation.log", rotation="10 MB")
    
    # Run simulation
    try:
        asyncio.run(run_multi_client_simulation(
            num_clients=args.clients,
            duration_minutes=args.duration,
            aggregator_url=args.aggregator
        ))
    except KeyboardInterrupt:
        logger.info("Simulation interrupted by user")
    except Exception as e:
        logger.error(f"Simulation failed: {e}")


if __name__ == "__main__":
    main()