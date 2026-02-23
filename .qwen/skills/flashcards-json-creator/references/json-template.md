# Flashcard JSON Template Reference

## Standard Structure

```json
{
  "topic": "Your Topic Name",
  "description": "Optional description of this topic",
  "cards": [
    {
      "question": "What is...?",
      "answer": "The complete answer."
    }
  ]
}
```

## Required Fields

- **`topic`** (string): The name that appears in the flashcards app header
- **`cards`** (array): Array of card objects, each with:
  - **`question`** (string): The question to display
  - **`answer`** (string): The answer to reveal

## Optional Fields

- **`description`** (string): Brief description shown in topic selection

## Example: Complete Topic File

```json
{
  "topic": "Python Basics",
  "description": "Fundamental Python programming concepts",
  "cards": [
    {
      "question": "What is a variable in Python?",
      "answer": "A variable is a named storage location in memory that holds a value. In Python, variables are created when you assign a value to them using the = operator (e.g., x = 5)."
    },
    {
      "question": "What are the basic data types in Python?",
      "answer": "The basic data types in Python include: int (integers), float (decimal numbers), str (strings), bool (True/False), list (ordered collections), tuple (immutable ordered collections), dict (key-value pairs), and set (unordered unique collections)."
    },
    {
      "question": "What is the difference between a list and a tuple?",
      "answer": "Lists are mutable (can be changed after creation) and use square brackets []. Tuples are immutable (cannot be changed after creation) and use parentheses (). Lists are slower but flexible; tuples are faster and protect data from modification."
    }
  ]
}
```

## Extraction Examples

### From Definition

**Source Text:**
> "A function is a reusable block of code that performs a specific task. Functions are defined using the 'def' keyword in Python."

**Extracted Card:**
```json
{
  "question": "What is a function in Python?",
  "answer": "A function is a reusable block of code that performs a specific task. Functions are defined using the 'def' keyword in Python."
}
```

### From Comparison

**Source Text:**
> "While lists are mutable and can be modified after creation, tuples are immutable and maintain their size throughout their lifetime."

**Extracted Card:**
```json
{
  "question": "What is the difference between a list and a tuple?",
  "answer": "Lists are mutable and can be modified after creation. Tuples are immutable and maintain their size throughout their lifetime."
}
```

### From Process Description

**Source Text:**
> "To create a class in Python: first, use the 'class' keyword. Second, name the class using PascalCase. Third, add a colon. Fourth, define methods inside with proper indentation."

**Extracted Card:**
```json
{
  "question": "How do you define a class in Python?",
  "answer": "1) Use the 'class' keyword, 2) Name the class using PascalCase, 3) Add a colon, 4) Define methods inside with proper indentation."
}
```

### From Why/Because Statement

**Source Text:**
> "Dictionary lookups are faster than list searches because dictionaries use hash tables, providing O(1) average case complexity."

**Extracted Card:**
```json
{
  "question": "Why are dictionary lookups faster than list searches?",
  "answer": "Dictionary lookups are faster because dictionaries use hash tables, providing O(1) average case complexity compared to O(n) for list searches."
}
```

## File Naming Convention

Use kebab-case for JSON filenames:
- `python-basics.json`
- `data-structures.json`
- `machine-learning-intro.json`
- `world-war-2.json`

## Validation Checklist

Before saving:
- [ ] Valid JSON syntax (use a validator if unsure)
- [ ] `topic` field is a non-empty string
- [ ] `cards` is an array with at least 1 card
- [ ] Each card has both `question` and `answer` fields
- [ ] Questions make sense without additional context
- [ ] Answers are complete and accurate

## Target Card Count

- **Minimum**: 5 cards (very focused topic)
- **Ideal**: 10-20 cards (one study session)
- **Maximum per file**: 50 cards (consider splitting if more)

## Common Mistakes to Avoid

### ❌ Missing Fields
```json
{
  "topic": "My Topic",
  "cards": [
    {
      "question": "What is X?"
      // Missing "answer" field!
    }
  ]
}
```

### ❌ Invalid JSON Syntax
```json
{
  "topic": "My Topic",  // Trailing comma not allowed in strict JSON
  "cards": [
    {
      "question": "What is X?",
      "answer": "It is Y",  // Trailing comma not allowed
    },
  ]
}
```

### ❌ Questions Requiring Context
```json
{
  "question": "What does this do?",  // Unclear what "this" refers to
  "answer": "It adds two numbers."
}
```

### ✅ Self-Contained Question
```json
{
  "question": "What does the '+' operator do when used with two integers?",
  "answer": "It adds the two integers and returns their sum."
}
```
