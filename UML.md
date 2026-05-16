```mermaid
classDiagram
    class run {
        <<entrypoint>>
        +main(prompt_id)
    }

    class ModelRunner {
        <<abstract>>
        +model: str
        +list_models()*
        +call_model(system_prompt, user_prompt)*
        +run(prompt_id)
    }

    class AnthropicRunner {
        +client: Anthropic
        +max_tokens: int
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class OpenAIRunner {
        +client: OpenAI
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class MistralRunner {
        +client: Mistral
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class InfomaniakRunner {
        +base_url: str
        +headers: dict
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class PublicAIRunner {
        +base_url: str
        +headers: dict
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class OllamaRunner {
        +list_models()
        +call_model(system_prompt, user_prompt)
    }

    class lib {
        <<module>>
        +parse_args()
        +load_system_prompt()
        +load_user_prompt(prompt_index)
        +save_response(prompt_folder, runner_folder, model, text)
        +save_statistics(prompt_id, runner, model, time, words)
    }

    class config {
        <<module>>
        +api_keys: dict
    }

    ModelRunner <|-- AnthropicRunner
    ModelRunner <|-- OpenAIRunner
    ModelRunner <|-- MistralRunner
    ModelRunner <|-- InfomaniakRunner
    ModelRunner <|-- PublicAIRunner
    ModelRunner <|-- OllamaRunner

    run --> AnthropicRunner : calls main()
    run --> OpenAIRunner : calls main()
    run --> MistralRunner : calls main()
    run --> InfomaniakRunner : calls main()
    run --> PublicAIRunner : calls main()
    run --> OllamaRunner : calls main()

    ModelRunner --> lib : uses
    AnthropicRunner --> config : api_keys
    OpenAIRunner --> config : api_keys
    MistralRunner --> config : api_keys
    InfomaniakRunner --> config : api_keys
    PublicAIRunner --> config : api_keys
```
