from mistralai.client import Mistral

from config import api_keys
from lib import parse_args
from model import ModelRunner

DEFAULT_MODEL = "mistral-large-latest"

avaiable_models = [
    'mistral-large-latest', 
    'mistral-medium-latest', 
    'mistral-small-latest',
    'mistral-medium-latest', 
    'mistral-medium', 
    'mistral-vibe-cli-with-tools', 
    'open-mistral-nemo', 
    'mistral-tiny-latest', 
    'codestral-latest', 
    'devstral-medium-latest', 
    'devstral-latest', 
    'mistral-vibe-cli-latest'
    # other models are available...
]

class MistralRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the MistralRunner with the specified model."""
        super().__init__(model)
        self.client = Mistral(api_key=api_keys["MISTRAL_API_KEY"], timeout_ms=120_000)


    def list_models(self):
        """List available models from the Mistral API."""
        models = [m.id for m in self.client.models.list().data]
        return models


    def call_model(self, system_prompt, user_prompt):
        """Run the Mistral model with the given system prompt and user prompt."""
        response = self.client.chat.complete(
            model = self.model,
            messages = [{
                    "role": "system",
                    "content": system_prompt
                }, {
                    "role": "user",
                    "content": user_prompt
                }]
        )
        return response.choices[0].message.content



def main(model=DEFAULT_MODEL, prompt_id=1):
    runner = MistralRunner(model)
    print("----- Mistral -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
