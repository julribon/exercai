import json

from ollama import chat
import requests

from config import api_keys
from lib import parse_args
from model import ModelRunner


DEFAULT_MODEL = "swiss-ai/apertus-70b-instruct"

avaiable_models = [
    'meta-llama/Llama-3.2-3B-Instruct', 
    'Cohere/Cohere-embed-multilingual-v3.0', 
    'Cohere/rerank-v3.5', 
    'allenai/Olmo-3.1-32B-Instruct', 
    'allenai/Olmo-3.1-32B-Think', 
    'utter-project/EuroLLM-22B-Instruct-2512', 
    'allenai/Olmo-3-7B-Instruct', 
    'swiss-ai/apertus-8b-instruct', 
    'swiss-ai/apertus-70b-instruct', 
    'aisingapore/Gemma-SEA-LION-v4-27B-IT', 
    'aisingapore/Qwen-SEA-LION-v4-32B-IT', 
    'mistralai/mistral-small-3-1', 
    'dicta-il/DictaLM-3.0-24B-Thinking'
 ]


class PublicAIRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the PublicAIRunner with the specified model."""
        super().__init__(model)
        self.base_url = "https://api.publicai.co/v1"
        self.headers = {
            'Authorization': f'Bearer {api_keys["PUBLICAI_API_KEY"]}',
            'Content-Type': 'application/json',
            'User-Agent': 'MyApp/1.0'
        }
    

    def list_models(self):
        """List available models from the PublicAI API."""
        url = self.base_url + "/models"
        response = requests.request("GET", url=url , headers=self.headers).json()
        models = [m['id'] for m in response['data']]
        return models


    def call_model(self, system_prompt, user_prompt):
        """Run the model with the given system prompt and user prompt."""
        url = self.base_url + "/chat/completions"

        data_dict = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        }
        data = json.dumps(data_dict)

        response = requests.request("POST", url=url, headers=self.headers, data=data)
        response_text = response.json()['choices'][0]['message']['content']
    
        response.close()

        return response_text
    


def main(model=DEFAULT_MODEL, prompt_id=1):
    runner = PublicAIRunner(model)
    print("----- PublicAI -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
