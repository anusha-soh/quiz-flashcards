#!/usr/bin/env python3
"""
Flashcards Simulator - A minimal, dark-themed flashcards application.
Loads flashcard data from JSON files and presents them in a random order.
"""

import json
import os
import random
import sys
import argparse
from pathlib import Path

# ANSI color codes for dark theme
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    
    # Foreground colors
    WHITE = "\033[97m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    RED = "\033[91m"
    
    # Background
    BG_BLACK = "\033[40m"
    BG_BLUE = "\033[44m"


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(topic_name: str, current: int, total: int):
    """Print the application header with topic and progress."""
    clear_screen()
    print(f"{Colors.BG_BLACK}{Colors.WHITE}", end="")
    print()
    print(f"  {Colors.CYAN}{Colors.BOLD}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}║{Colors.RESET}{Colors.BG_BLACK}  {Colors.YELLOW}{Colors.BOLD}FLASHCARDS SIMULATOR{Colors.RESET}{Colors.BG_BLACK}{Colors.CYAN}{Colors.BOLD}                        ║{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}╠════════════════════════════════════════════════════════╣{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}║{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}Topic: {Colors.DIM}{topic_name[:45]:<45}{Colors.RESET}{Colors.BG_BLACK}{Colors.CYAN}{Colors.BOLD} ║{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}║{Colors.RESET}{Colors.BG_BLACK}  {Colors.GREEN}Progress: {Colors.WHITE}{current}/{total} cards{Colors.DIM}{' ' * 35}{Colors.RESET}{Colors.BG_BLACK}{Colors.CYAN}{Colors.BOLD} ║{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}╚════════════════════════════════════════════════════════╝{Colors.RESET}")
    print()


def print_card(question: str, answer: str = None, show_answer: bool = False):
    """Print a flashcard with question and optionally the answer."""
    print(f"  {Colors.BLUE}{Colors.BOLD}┌──────────────────────────────────────────────────────┐{Colors.RESET}")
    print(f"  {Colors.BLUE}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.CYAN}{Colors.BOLD}QUESTION:{Colors.RESET}{Colors.BG_BLACK}                                              {Colors.BLUE}{Colors.BOLD}│{Colors.RESET}")
    print(f"  {Colors.BLUE}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{' ' * 54}{Colors.RESET}{Colors.BLUE}{Colors.BOLD}│{Colors.RESET}")
    
    # Word wrap question
    wrapped_question = wrap_text(question, 54)
    for line in wrapped_question:
        print(f"  {Colors.BLUE}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{line:<54}{Colors.RESET}{Colors.BLUE}{Colors.BOLD}│{Colors.RESET}")
    
    print(f"  {Colors.BLUE}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{' ' * 54}{Colors.RESET}{Colors.BLUE}{Colors.BOLD}│{Colors.RESET}")
    print(f"  {Colors.BLUE}{Colors.BOLD}└──────────────────────────────────────────────────────┘{Colors.RESET}")
    print()
    
    if show_answer and answer:
        print(f"  {Colors.GREEN}{Colors.BOLD}┌──────────────────────────────────────────────────────┐{Colors.RESET}")
        print(f"  {Colors.GREEN}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.YELLOW}{Colors.BOLD}ANSWER:{Colors.RESET}{Colors.BG_BLACK}                                               {Colors.GREEN}{Colors.BOLD}│{Colors.RESET}")
        print(f"  {Colors.GREEN}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{' ' * 54}{Colors.RESET}{Colors.GREEN}{Colors.BOLD}│{Colors.RESET}")
        
        # Word wrap answer
        wrapped_answer = wrap_text(answer, 54)
        for line in wrapped_answer:
            print(f"  {Colors.GREEN}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{line:<54}{Colors.RESET}{Colors.GREEN}{Colors.BOLD}│{Colors.RESET}")
        
        print(f"  {Colors.GREEN}{Colors.BOLD}│{Colors.RESET}{Colors.BG_BLACK}  {Colors.WHITE}{' ' * 54}{Colors.RESET}{Colors.GREEN}{Colors.BOLD}│{Colors.RESET}")
        print(f"  {Colors.GREEN}{Colors.BOLD}└──────────────────────────────────────────────────────┘{Colors.RESET}")
        print()


def wrap_text(text: str, width: int) -> list:
    """Wrap text to specified width."""
    words = text.split()
    lines = []
    current_line = ""
    
    for word in words:
        if len(current_line) + len(word) + 1 <= width:
            if current_line:
                current_line += " " + word
            else:
                current_line = word
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    
    if current_line:
        lines.append(current_line)
    
    return lines if lines else [""]


def print_controls(show_answer: bool):
    """Print control instructions."""
    print(f"  {Colors.DIM}───────────────────────────────────────────────────────{Colors.RESET}")
    if not show_answer:
        print(f"  {Colors.WHITE}[SPACE] Reveal Answer  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[N] Next  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[P] Previous{Colors.RESET}")
    else:
        print(f"  {Colors.WHITE}[SPACE] Next Card  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[N] Next  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[P] Previous{Colors.RESET}")
    print(f"  {Colors.WHITE}[S] Shuffle  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[C] Change Topic  {Colors.DIM}|{Colors.RESET} {Colors.WHITE}[Q] Quit{Colors.RESET}")
    print()


def load_topic_file(filepath: str) -> dict:
    """Load a topic JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Validate structure
        if 'topic' not in data:
            raise ValueError("Missing 'topic' field")
        if 'cards' not in data or not isinstance(data['cards'], list):
            raise ValueError("Missing or invalid 'cards' field")
        
        # Validate cards have required fields
        for i, card in enumerate(data['cards']):
            if 'question' not in card or 'answer' not in card:
                raise ValueError(f"Card {i+1} missing 'question' or 'answer' field")
        
        return data
    except json.JSONDecodeError as e:
        print(f"{Colors.RED}Error: Invalid JSON in {filepath}: {e}{Colors.RESET}")
        return None
    except FileNotFoundError:
        print(f"{Colors.RED}Error: File not found: {filepath}{Colors.RESET}")
        return None
    except ValueError as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        return None


def find_topic_files(data_dir: str = "flashcards-data") -> list:
    """Find all JSON topic files in the data directory."""
    topic_files = []
    data_path = Path(data_dir)
    
    if not data_path.exists():
        return topic_files
    
    for filepath in data_path.glob("*.json"):
        if filepath.name != "TEMPLATE.json":
            topic_files.append(filepath)
    
    return sorted(topic_files)


def select_topic(topic_files: list) -> str:
    """Display topic selection menu and return selected file path."""
    if not topic_files:
        print(f"{Colors.YELLOW}No topic files found in flashcards-data/ directory.{Colors.RESET}")
        print(f"{Colors.DIM}Create a JSON file or use --topic to specify a path.{Colors.RESET}")
        print()
        return None
    
    print(f"{Colors.BG_BLACK}{Colors.WHITE}", end="")
    print()
    print(f"  {Colors.CYAN}{Colors.BOLD}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}║{Colors.RESET}{Colors.BG_BLACK}  {Colors.YELLOW}{Colors.BOLD}SELECT A TOPIC{Colors.RESET}{Colors.BG_BLACK}{Colors.CYAN}{Colors.BOLD}                                      ║{Colors.RESET}")
    print(f"  {Colors.CYAN}{Colors.BOLD}╚════════════════════════════════════════════════════════╝{Colors.RESET}")
    print()
    
    for i, filepath in enumerate(topic_files, 1):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            topic_name = data.get('topic', filepath.stem)
        except:
            topic_name = filepath.stem
        
        print(f"  {Colors.WHITE}[{Colors.GREEN}{i}{Colors.WHITE}]{Colors.RESET} {Colors.CYAN}{topic_name}{Colors.RESET}")
        print(f"      {Colors.DIM}{filepath}{Colors.RESET}")
        print()
    
    print(f"  {Colors.WHITE}[{Colors.GREEN}0{Colors.WHITE}]{Colors.RESET} {Colors.RED}Quit{Colors.RESET}")
    print()
    
    while True:
        try:
            choice = input(f"  {Colors.YELLOW}Select topic (0-{len(topic_files)}): {Colors.RESET}").strip()
            choice_num = int(choice)
            
            if choice_num == 0:
                return None
            elif 1 <= choice_num <= len(topic_files):
                return str(topic_files[choice_num - 1])
            else:
                print(f"  {Colors.RED}Invalid choice. Please enter 0-{len(topic_files)}.{Colors.RESET}")
        except ValueError:
            print(f"  {Colors.RED}Invalid input. Please enter a number.{Colors.RESET}")


def run_flashcards(topic_data: dict, topic_path: str):
    """Run the flashcards session."""
    cards = topic_data['cards'].copy()
    topic_name = topic_data['topic']
    
    if not cards:
        print(f"{Colors.RED}No cards in this topic.{Colors.RESET}")
        input(f"{Colors.DIM}Press Enter to continue...{Colors.RESET}")
        return
    
    # Shuffle cards
    random.shuffle(cards)
    
    current_index = 0
    show_answer = False
    
    while True:
        current_card = cards[current_index]
        
        print_header(topic_name, current_index + 1, len(cards))
        print_card(
            current_card['question'],
            current_card.get('answer', ''),
            show_answer
        )
        print_controls(show_answer)
        
        # Get user input
        try:
            key = input(f"  {Colors.YELLOW}> {Colors.RESET}").strip().lower()
        except EOFError:
            key = 'q'
        
        if key == '' or key == ' ':
            # Space/Enter: reveal answer or next card
            if not show_answer:
                show_answer = True
            else:
                # Move to next card
                current_index = (current_index + 1) % len(cards)
                show_answer = False
        elif key == 'n':
            # Next card
            current_index = (current_index + 1) % len(cards)
            show_answer = False
        elif key == 'p':
            # Previous card
            current_index = (current_index - 1) % len(cards)
            show_answer = False
        elif key == 's':
            # Shuffle
            random.shuffle(cards)
            current_index = 0
            show_answer = False
        elif key == 'c':
            # Change topic - return to signal caller
            return 'change_topic'
        elif key == 'q':
            # Quit
            print(f"\n  {Colors.GREEN}Goodbye! Keep learning!{Colors.RESET}\n")
            return 'quit'
        else:
            # Unknown key - just refresh
            pass


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Flashcards Simulator - A minimal, dark-themed flashcards application"
    )
    parser.add_argument(
        '--topic', '-t',
        type=str,
        help='Path to a specific topic JSON file'
    )
    parser.add_argument(
        '--data-dir', '-d',
        type=str,
        default='flashcards-data',
        help='Directory containing topic JSON files (default: flashcards-data)'
    )
    
    args = parser.parse_args()
    
    # Set console title on Windows
    if os.name == 'nt':
        os.system('title Flashcards Simulator')
    
    while True:
        topic_path = None
        topic_data = None
        
        # If topic specified via command line
        if args.topic:
            topic_path = args.topic
            topic_data = load_topic_file(topic_path)
            if not topic_data:
                print(f"{Colors.RED}Failed to load topic. Exiting.{Colors.RESET}")
                sys.exit(1)
        else:
            # Find and select topic
            topic_files = find_topic_files(args.data_dir)
            topic_path = select_topic(topic_files)
            
            if not topic_path:
                print(f"\n  {Colors.GREEN}Goodbye!{Colors.RESET}\n")
                sys.exit(0)
            
            topic_data = load_topic_file(topic_path)
            if not topic_data:
                continue
        
        # Run flashcards session
        result = run_flashcards(topic_data, topic_path)
        
        if result == 'quit':
            sys.exit(0)
        elif result == 'change_topic':
            # Loop back to topic selection
            args.topic = None
            continue
        else:
            # Session ended normally
            sys.exit(0)


if __name__ == '__main__':
    main()
