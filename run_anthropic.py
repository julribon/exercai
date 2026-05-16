from anthropic import Anthropic

from config import api_keys
from lib import parse_args
from model import ModelRunner
from run_openai import OpenAIRunner

DEFAULT_MODEL = "claude-opus-4-7"

avaiable_models = [
    'claude-opus-4-7', 
    'claude-sonnet-4-6', 
    'claude-opus-4-6', 
    'claude-opus-4-5-20251101', 
    'claude-haiku-4-5-20251001', 
    'claude-sonnet-4-5-20250929', 
    'claude-opus-4-1-20250805'
]


class AnthropicRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the AnthropicRunner with the specified model."""
        super().__init__(model)
        self.client = Anthropic(api_key=api_keys["ANTHROPIC_API_KEY"])
        self.max_tokens = 4096

    def list_models(self):
        """List available models from the Anthropic API."""
        models = [m.id for m in self.client.models.list()]
        return models
    
    def call_model(self, system_prompt, user_prompt):
        """Run the Anthropic model with the given system prompt and user prompt."""

        # Get a response using the specified model, system prompt, and user prompt
        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system_prompt,
            messages=[{
                "role": "user",
                "content": user_prompt
            }]
        )
        return message.content[0].text


def main(model=DEFAULT_MODEL, prompt_id=1):
    runner = AnthropicRunner(model)
    print("----- Anthropic -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
