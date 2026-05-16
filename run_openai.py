from openai import OpenAI

from config import api_keys
from lib import parse_args
from model import ModelRunner

DEFAULT_MODEL = "gpt-5.4"

avaiable_models = [
    'gpt-4', 
    'gpt-3.5-turbo', 
    'gpt-5.4-mini', 
    'gpt-5.4', 
    'gpt-5.4-nano', 
    'davinci-002', 
    'babbage-002', 
    'gpt-3.5-turbo-instruct'
    # other models are available...
]

class OpenAIRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the OpenAIRunner with the specified model."""
        super().__init__(model)
        self.client = OpenAI(api_key=api_keys["OPENAI_API_KEY"])


    def list_models(self):
        """List available models from the OpenAI API."""
        models = [m.id for m in self.client.models.list()]
        return models


    def call_model(self, system_prompt, user_prompt):
        """Run the OpenAI model with the given system prompt and user prompt."""
        response = self.client.responses.create(
            model=self.model,
            instructions=system_prompt,
            input=user_prompt,
        )
        return response.output_text
    

def main(model=DEFAULT_MODEL, prompt_id=1):
    runner = OpenAIRunner(model)
    print("----- OpenAI -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
