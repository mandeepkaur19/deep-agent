import asyncio
import json
from abc import ABC, abstractmethod
from openai import OpenAI
import os
from dotenv import load_dotenv
import logging
from functools import lru_cache

load_dotenv()

class BaseAgent(ABC):
    def __init__(self, name, system_prompt, config_path="config.json"):
        self.name = name
        self.system_prompt = system_prompt
        with open(config_path, "r") as f:
            self.config = json.load(f)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.logger = logging.getLogger(self.name)
        self.logger.setLevel(getattr(logging, self.config.get("log_level", "INFO")))

    @abstractmethod
    async def execute(self, task):
        """Execute the task asynchronously."""
        pass

    def communicate(self, message, other_agent):
        """Send a message to another agent (placeholder for inter-agent comms)."""
        self.logger.info(f"{self.name} -> {other_agent.name}: {message}")
        # In a full implementation, this could use queues or shared memory

    @lru_cache(maxsize=128)
    def call_openai(self, user_prompt):
        """Helper to call OpenAI with system prompt."""
        try:
            response = self.client.chat.completions.create(
                model=self.config["openai_model"],
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=self.config["max_tokens_per_call"]
            )
            self.logger.info(f"Tokens used by {self.name}: {response.usage.total_tokens}")
            return response.choices[0].message.content
        except Exception as e:
            self.logger.error(f"OpenAI error in {self.name}: {e}")
            return f"Error: {e}"