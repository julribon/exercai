import run_anthropic, run_infomaniak, run_ollama, run_openai, run_publicai, run_mistral
from lib import parse_args


def main(prompt_id):
    # Run models with the provided user prompt
    run_openai.main(model="gpt-5.4", prompt_id=prompt_id)
    #run_openai.main(model="gpt-5.3-codex", prompt_id=prompt_id)
    run_anthropic.main(model="claude-opus-4-7", prompt_id=prompt_id) 
    #run_anthropic.main(model="claude-sonnet-4-6", prompt_id=prompt_id) 
    run_mistral.main(model="mistral-large-latest", prompt_id=prompt_id)
    run_infomaniak.main(model="mistral3", prompt_id=prompt_id) # Mistral-Small-3.2-24B-Instruct-2506
    ##run_infomaniak.main(model="llama3", prompt_id=prompt_id) # Llama 3.3
    #run_ollama.main(model="mistral", prompt_id=prompt_id) # Mistral 7B 
    ##run_ollama.main(model="MichelRosselli/apertus", prompt_id=prompt_id) # Apertus 8B Instruct
    run_publicai.main(model="swiss-ai/apertus-70b-instruct", prompt_id=prompt_id)
    #run_publicai.main(model="swiss-ai/apertus-8b-instruct", prompt_id=prompt_id)

    '''
    python run_openai.py -m gpt-5.4 -p 3
    python run_anthropic.py -m claude-opus-4-7 -p 3
    python run_publicai.py -m swiss-ai/apertus-70b-instruct -p 3
    python run_infomaniak.py -m mistral3 -p 3
    python run_ollama.py -m mistral -p 3
    '''


if __name__ == "__main__":
    # Parse command-line arguments to get the user prompt
    args = parse_args()
    prompt_id = args.user_prompt
    main(prompt_id)

