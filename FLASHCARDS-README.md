# Flashcards Simulator

A minimal, dark-themed terminal flashcards application. Load flashcard data from JSON files and study them in random order.

## Requirements

- Python 3.10 or higher
- [uv](https://docs.astral.sh/uv/) package manager

## Installation

1. **Install uv** (if not already installed):

   ```bash
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/install.ps1 | iex"

   # macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Navigate to the project directory**:

   ```bash
   cd C:\Users\HP\Desktop\Piaic-quiz
   ```

3. **Sync dependencies** (this project uses stdlib only, so it's fast):

   ```bash
   uv sync
   ```

## Running the App

### Start with topic selection menu:

```bash
uv run python flashcards.py
```

### Start with a specific topic:

```bash
uv run python flashcards.py --topic flashcards-data/python-basics.json
```

### Use a custom data directory:

```bash
uv run python flashcards.py --data-dir path/to/your/topics
```

## Controls

| Key | Action |
|-----|--------|
| `ENTER` | Reveal answer / Next card |
| `N` | Next card |
| `P` | Previous card |
| `S` | Shuffle deck |
| `C` | Change topic |
| `Q` | Quit |

## Creating New Topic Files

### Step 1: Copy the Template

Copy `flashcards-data/TEMPLATE.json` and rename it to your topic name:

```bash
# Example: Create a new topic file
copy flashcards-data\TEMPLATE.json flashcards-data\data-structures.json
```

### Step 2: Edit the JSON File

Open the file and modify:

1. **`topic`**: Your topic name (required)
2. **`description`**: Optional description
3. **`cards`**: Array of question/answer pairs (required)

### JSON Structure

```json
{
  "topic": "Your Topic Name",
  "description": "Optional description",
  "cards": [
    {
      "question": "Your question here?",
      "answer": "The complete answer goes here."
    },
    {
      "question": "Another question?",
      "answer": "Another answer."
    }
  ]
}
```

### Example: Creating a JavaScript Topic

Create `flashcards-data/javascript-basics.json`:

```json
{
  "topic": "JavaScript Basics",
  "description": "Core JavaScript concepts",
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

### Step 3: Run and Study

```bash
uv run python flashcards.py
```

Select your new topic from the menu!

## Tips

- **Keep questions focused**: One concept per card
- **Use clear answers**: Be specific and complete
- **Organize by topic**: Create separate JSON files for different subjects
- **Study regularly**: Shuffle often to prevent memorizing order

## File Structure

```
Piaic-quiz/
├── flashcards.py              # Main application
├── pyproject.toml             # uv project configuration
├── FLASHCARDS-README.md       # This file
└── flashcards-data/           # Topic JSON files
    ├── .gitkeep
    ├── TEMPLATE.json          # Copy this for new topics
    └── python-basics.json     # Sample topic
```

## Troubleshooting

### "No topic files found"

Make sure you have `.json` files in the `flashcards-data/` directory (except `TEMPLATE.json`).

### "Invalid JSON" error

Check your JSON syntax. Use a JSON validator or ensure:
- All strings use double quotes `"`
- Commas separate array/object elements
- No trailing commas
- Braces and brackets are properly closed

### Terminal colors not showing

The app uses ANSI color codes. Most modern terminals support them. If colors don't display correctly, the app will still function.

## License

MIT License - Feel free to modify and use as needed!
