#!/usr/bin/env python
import sys
from github_profile_hr_optimizer.crew import GithubProfileHrOptimizerCrew

def get_username_interactive(default: str = 'jsrinandhan') -> str:
    """Prompts for a GitHub username in interactive terminals, else returns default."""
    try:
        if sys.stdin.isatty():
            username = input(f"Enter GitHub username to analyze [Default: {default}]: ").strip()
            if username:
                return username
    except Exception:
        pass
    return default

def run():
    """
    Run the crew.
    """
    username = ""
    # Support both: python main.py run <username>  and  run_crew <username>
    if len(sys.argv) > 1:
        if sys.argv[1] == 'run':
            username = sys.argv[2] if len(sys.argv) > 2 else ""
        else:
            username = sys.argv[1]
            
    if not username:
        username = get_username_interactive()
        
    print(f"[*] Starting GithubProfileHrOptimizerCrew for user: {username}")
    inputs = {
        'github_username': username
    }
    GithubProfileHrOptimizerCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    try:
        # Resolve command offset if run as: python main.py train <iterations> <filename> <username>
        is_direct = len(sys.argv) > 1 and sys.argv[1] == 'train'
        offset = 1 if is_direct else 0
        
        n_iterations = int(sys.argv[offset + 1]) if len(sys.argv) > (offset + 1) else 2
        filename = sys.argv[offset + 2] if len(sys.argv) > (offset + 2) else "training.json"
        username = sys.argv[offset + 3] if len(sys.argv) > (offset + 3) else "jsrinandhan"
        
        print(f"[*] Training crew for {n_iterations} iterations, saving to {filename}, using user: {username}")
        inputs = {
            'github_username': username
        }
        GithubProfileHrOptimizerCrew().crew().train(n_iterations=n_iterations, filename=filename, inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        is_direct = len(sys.argv) > 1 and sys.argv[1] == 'replay'
        offset = 1 if is_direct else 0
        task_id = sys.argv[offset + 1]
        
        print(f"[*] Replaying crew execution from task_id: {task_id}")
        GithubProfileHrOptimizerCrew().crew().replay(task_id=task_id)

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    try:
        is_direct = len(sys.argv) > 1 and sys.argv[1] == 'test'
        offset = 1 if is_direct else 0
        
        n_iterations = int(sys.argv[offset + 1]) if len(sys.argv) > (offset + 1) else 2
        openai_model_name = sys.argv[offset + 2] if len(sys.argv) > (offset + 2) else "gemini/gemini-2.5-flash"
        username = sys.argv[offset + 3] if len(sys.argv) > (offset + 3) else "jsrinandhan"
        
        print(f"[*] Testing crew for {n_iterations} iterations using model {openai_model_name} and user: {username}")
        inputs = {
            'github_username': username
        }
        GithubProfileHrOptimizerCrew().crew().test(n_iterations=n_iterations, openai_model_name=openai_model_name, inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [<args>]\nCommands: run, train, replay, test")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        # Fallback to run if user inputs username directly as parameter
        run()
