from abc import ABC, abstractmethod
import time

from lib import load_system_prompt, load_user_prompt, save_response, save_statistics


class ModelRunner(ABC):

    def __init__(self, model):
        """Initialize the ModelRunner."""
        self.model = model

    @abstractmethod
    def list_models(self):
        """Return a list of available models."""
        return []

    @abstractmethod
    def call_model(self, system_prompt, user_prompt):
        """Run the model and return the model name with the response text."""
        return "Response from model"

    def run(self, prompt_id):
        """Load prompts, run the model, and save the response."""

        # Load system and user prompts
        system_prompt = load_system_prompt()
        user_prompt = load_user_prompt(prompt_id)

        # Run the model and get the response
        t0 = time.perf_counter()
        response_text = self.call_model(system_prompt, user_prompt)
        t1 = time.perf_counter()
        elapsed_time = t1 - t0
        word_count = len(response_text.split())
        print(f"Elapsed: {elapsed_time:.3f}s | Words: {word_count}")

        prompt_folder = f"user_prompt_{prompt_id}" 
        runner_folder = self.__class__.__name__.replace("Runner", "").lower()

        save_statistics(prompt_id, runner_folder, self.model, elapsed_time, word_count)
        
        # Save the response to a text file without overwriting an existing file
        save_response(prompt_folder, runner_folder, self.model, response_text)

