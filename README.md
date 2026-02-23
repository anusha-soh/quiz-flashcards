# Flashcards Simulator

A minimal, dark-themed terminal flashcards application with AI-powered content generation.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Package Manager](https://img.shields.io/badge/Package%20Manager-uv-orange.svg)

## Features

- 🎴 **Dark-themed CLI interface** - Easy on the eyes for long study sessions
- 📚 **JSON-based flashcards** - Simple format for creating and sharing topics
- 🔄 **Randomized study** - Cards are shuffled automatically for better retention
- 🤖 **AI-powered content generation** - Use the built-in skill to convert notes/textbooks into flashcards
- ⌨️ **Keyboard shortcuts** - Navigate quickly without leaving the flow
- 📝 **Template system** - Start creating topics in seconds

## Quick Start

### Prerequisites

- Python 3.10 or higher
- [uv](https://docs.astral.sh/uv/) package manager

### Installation

1. **Install uv** (if not already installed):

   ```bash
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/install.ps1 | iex"

   # macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Clone the repository**:

   ```bash
   git clone <your-repo-url>
   cd flashcard-system
   ```

3. **Sync dependencies**:

   ```bash
   uv sync
   ```

4. **Run the app**:

   ```bash
   uv run python flashcards.py
   ```

## Usage

### Starting the App

**Topic selection menu:**
```bash
uv run python flashcards.py
```

**Specific topic:**
```bash
uv run python flashcards.py --topic flashcards-data/why-ai-is-non-negotiable.json
```

**Custom data directory:**
```bash
uv run python flashcards.py --data-dir path/to/your/topics
```

### Controls

| Key | Action |
|-----|--------|
| `ENTER` / `SPACE` | Reveal answer / Next card |
| `N` | Next card |
| `P` | Previous card |
| `S` | Shuffle deck |
| `C` | Change topic |
| `Q` | Quit |

## Creating Flashcards

### Method 1: Manual Creation

1. **Copy the template**:
   ```bash
   cp flashcards-data/TEMPLATE.json flashcards-data/my-topic.json
   ```

2. **Edit the JSON file**:
   ```json
   {
     "topic": "My Topic",
     "description": "Brief description",
     "cards": [
       {
         "question": "What is...?",
         "answer": "The answer goes here."
       }
     ]
   }
   ```

3. **Run and study**:
   ```bash
   uv run python flashcards.py
   ```

### Method 2: AI-Powered Generation (Recommended)

Use the built-in **Flashcards JSON Creator** skill to automatically convert notes, textbooks, or markdown files into flashcards:

```
Create flashcards from my notes in study-guide.md
Convert this textbook chapter to flashcards JSON
Generate quiz cards from python-basics.md
```

The skill will:
- Analyze your source material
- Extract key concepts and definitions
- Generate properly formatted JSON with 10-20 cards
- Save it to `flashcards-data/` ready to use

**Example workflow:**
```bash
# Have your notes ready
# Ask the AI agent to create flashcards
"Create flashcards from my machine-learning-notes.md file"

# The skill generates: flashcards-data/machine-learning.json
# Run immediately:
uv run python flashcards.py --topic flashcards-data/machine-learning.json
```

## Project Structure

```
flashcard-system/
├── flashcards.py                    # Main application
├── pyproject.toml                   # Project configuration
├── README.md                        # This file
├── FLASHCARDS-README.md             # Legacy documentation
├── .gitignore                       # Git ignore rules
├── .qwen/
│   └── skills/
│       └── flashcards-json-creator/ # AI skill for auto-generating cards
│           ├── SKILL.md             # Skill configuration
│           └── README.md            # Skill documentation
└── flashcards-data/                 # Topic JSON files
    ├── .gitkeep
    ├── TEMPLATE.json                # Template for new topics
    ├── why-ai-is-non-negotiable.json # Sample topic (30 cards)
    └── ...                          # Your topics
```

## JSON Format Specification

```json
{
  "topic": "Topic Name (required)",
  "description": "Optional description of the topic",
  "cards": [
    {
      "question": "Your question here?",
      "answer": "Complete answer goes here."
    }
  ]
}
```

### Best Practices

- **10-20 cards per topic** - Ideal for one study session
- **One concept per card** - Avoid combining multiple ideas
- **Clear, self-contained questions** - Should make sense without context
- **Complete answers** - 1-4 sentences typically
- **Use kebab-case filenames** - `my-topic-name.json`

## Examples

### Sample Topics

The project includes a sample topic: **Why AI Is Non-Negotiable** (30 cards) covering:
- 8 core objections to AI
- Detailed responses to each objection
- Historical context and key concepts

### Creating a JavaScript Topic

```json
{
  "topic": "JavaScript Basics",
  "description": "Core JavaScript concepts for beginners",
  "cards": [
    {
      "question": "What is a closure in JavaScript?",
      "answer": "A closure is a function that has access to variables from its outer (enclosing) scope, even after the outer function has returned."
    },
    {
      "question": "What is the difference between let and var?",
      "answer": "'var' is function-scoped and can be redeclared. 'let' is block-scoped and cannot be redeclared in the same scope."
    }
  ]
}
```

## Troubleshooting

### "No topic files found"
Ensure you have `.json` files in `flashcards-data/` (excluding `TEMPLATE.json`).

### "Invalid JSON" error
Check your JSON syntax:
- Use double quotes `"` for strings
- No trailing commas
- Properly closed braces and brackets

### Terminal colors not showing
The app uses ANSI color codes. Most modern terminals support them. The app works without colors.

## Development

### Running Tests
(Add your test framework here if needed)

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - Feel free to modify and use as needed!

## Acknowledgments

- Built with Python stdlib only (no external dependencies)
- AI skill integration powered by Qwen Code agent system
- Inspired by spaced repetition learning systems
