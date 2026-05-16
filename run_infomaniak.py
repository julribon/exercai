import json

from ollama import chat
import requests

from config import api_keys
from lib import parse_args
from model import ModelRunner


INFOMANIAK_PRODUCT_ID = "108113"

DEFAULT_MODEL = "mistral3"  # Mistral-Small-3.2-24B-Instruct-2506

avaiable_models = [
    "whisper",
    "llama3",
    "flux",
    "granite",
    "bge_multilingual_gemma2",
    "mini_lm_l12_v2",
    "mistral3",
    "qwen3",
    "gemma3n"
]


class InfomaniakRunner(ModelRunner):
	
    def __init__(self, model):
        """Initialize the InfomaniakRunner with the specified model."""
        super().__init__(model) 
        self.base_url = f"https://api.infomaniak.com"
        self.headers = {
            'Authorization': f'Bearer {api_keys["INFOMANIAK_API_KEY"]}',
            'Content-Type': 'application/json',
        }


    def list_models(self):
        """List available models for the Infomaniak API."""
        url = self.base_url + f"/1/ai/{INFOMANIAK_PRODUCT_ID}/openai/models"
        response = requests.request("GET", url=url, headers=self.headers).json()
        models = [m['id'] for m in response['data']]
        return models
    
    
    def call_model(self, system_prompt, user_prompt):
        """Run the model with the given system prompt and user prompt."""
        url = self.base_url + f"/2/ai/{INFOMANIAK_PRODUCT_ID}/openai/v1/chat/completions"

        # Prepare the data payload for the API request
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
    runner = InfomaniakRunner(model)
    print("----- Infomaniak -----")
    print("Available models:", runner.list_models())
    print(f"Running model {model}...")
    runner.run(prompt_id)


if __name__ == "__main__":
    args = parse_args()
    model = args.model
    prompt_id = args.user_prompt

    if not model: model = DEFAULT_MODEL
    main(model, prompt_id)
