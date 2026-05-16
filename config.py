import os

api_keys = {
    'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
    'ANTHROPIC_API_KEY': os.getenv('ANTHROPIC_API_KEY'),
    'INFOMANIAK_API_KEY': os.getenv('INFOMANIAK_API_KEY'),
    'PUBLICAI_API_KEY': os.getenv('PUBLICAI_API_KEY'),
    'MISTRAL_API_KEY': os.getenv('MISTRAL_API_KEY')
}
