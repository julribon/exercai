import argparse
import os


# ---------- Arguments ----------

def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser()

    # Add an argument for the user prompt file
    parser.add_argument(
        "-p", "--user-prompt",
        default="1", 
        help="User prompt index.",
    )

    parser.add_argument(
        "-m", "--model", 
        help="Model name.",
    )

    return parser.parse_args()


# ---------- Prompts ----------

def load_prompt(file_path):
    """Load a prompt from a text file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()


def load_system_prompt():
    """Load the system prompt."""
    return load_prompt(os.path.join("prompts", "system_prompt.txt"))


def load_user_prompt(prompt_index):
    """Load a user prompt based on the provided index."""
    user_prompt_file = f"user_prompt_{prompt_index}.txt"
    return load_prompt(os.path.join("prompts", user_prompt_file))


# ---------- Responses ----------

def save_statistics(prompt_id, runner, model, elapsed_time, word_count):
    """Save the statistics of a model run."""
    content = f"PromptID:{prompt_id}, Runner:{runner}, Model:{model}, ElapsedTime:{elapsed_time:.3f}s, Words:{word_count}\n"

    with open("statistics.txt", "a", encoding="utf-8") as file:
        file.write(content)


def save_response(prompt_folder, runner_folder, model, response_text):
    """Save the response to a text file without overwriting an existing file."""

    model = model.replace("/", "_")  # Replace slashes in model name for file naming

    # Create the output directory if it doesn't exist
    output_dir = os.path.join("responses", prompt_folder, runner_folder, model)
    os.makedirs(output_dir, exist_ok=True)

    # Define base name and extension for the output file
    prefix = model + "_response_"
    counter = 1
    extension = ".qmd"
    file_name = f"{prefix}{counter}{extension}"

    output_file = os.path.join(output_dir, f"{file_name}")

    # If the file already exists, append a counter to the base name
    while os.path.exists(output_file):
        counter += 1
        output_file = os.path.join(output_dir, f"{prefix}{counter}{extension}")

    # Write the response to the file
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(response_text)

    print(f"Response saved to {output_file}")