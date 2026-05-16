import ollama

from lib import parse_args
from model import ModelRunner


DEFAULT_MODEL = "mistral"

avaiable_models = [
    "mistral",
    "MichelRosselli/apertus"
]

class OllamaRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the OllamaRunner with the specified model."""
        super().__init__(model) 

    def list_models(self):
        """List available models in Ollama."""
        models = [m['model'].replace(":latest", "") for m in ollama.list()['models']]
        return models
    
    def call_model(self, system_prompt, user_prompt):
        """Run the Ollama model with the given system prompt and user prompt."""

        # Local AI with Ollama using  as LLM
        # No need to set API key, Ollama runs locally and does not require authentication by default.
        response = ollama.chat(
            model=self.model,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_prompt}
            ]
        )
        return response.message.content


def main(model=DEFAULT_MODEL, prompt_id=1):
    runner = OllamaRunner(model)
    print("----- Ollama -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
