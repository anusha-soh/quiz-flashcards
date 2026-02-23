---
name: flashcards-json-creator
description: |
  Analyze text or markdown files and generate flashcard JSON for the flashcards simulator.
  Extracts key concepts, definitions, and Q&A pairs from study materials.

  Use when: converting notes to flashcards, creating quiz data from textbooks,
  or generating flashcards-data JSON from markdown/text files.
---

## Purpose

This skill analyzes text or markdown files containing educational content and converts them into properly formatted JSON files for the flashcards simulator (`flashcards-data/*.json`).

## When to Use

Activate this skill when the user wants to:
- Convert study notes into flashcards
- Create flashcard JSON from textbook chapters
- Generate quiz data from markdown documentation
- Transform any educational text into Q&A format

## Workflow

### Step 1: Identify Source Material

Ask the user:
1. What file(s) contain the source material? (`.txt`, `.md`, `.pdf` content)
2. What topic name should appear in the flashcards?
3. Any specific focus areas or should you extract all concepts?

### Step 2: Read and Analyze Content

Read the source file(s) and identify:
- **Definitions**: "X is...", "X refers to...", "called X"
- **Key concepts**: Important terms, principles, or ideas
- **Relationships**: Comparisons, differences, hierarchies
- **Processes**: Step-by-step explanations
- **Examples**: Illustrative cases that test understanding

### Step 3: Extract Q&A Pairs

For each concept, create a flashcard:

**Good Questions:**
- Clear and specific
- Test understanding, not just recognition
- One concept per card
- Use "What is...", "How does...", "Why does...", "What's the difference between..."

**Good Answers:**
- Complete but concise
- Include context when needed
- Use examples if they clarify
- 1-4 sentences typically

### Step 4: Generate JSON File

Create the JSON file in `flashcards-data/` directory:

```json
{
  "topic": "[Topic Name from User]",
  "description": "Generated from [source-file] on [date]",
  "cards": [
    {
      "question": "Extracted question?",
      "answer": "Extracted answer."
    }
  ]
}
```

**File naming**: Use kebab-case topic name, e.g., `data-structures.json`, `python-oop.json`

### Step 5: Validate Output

Before finalizing:
- [ ] JSON is valid (proper syntax)
- [ ] All cards have both `question` and `answer` fields
- [ ] Questions are clear without needing context
- [ ] Answers are complete and accurate to source
- [ ] 10-20 cards is a good target (adjust based on content)

## Extraction Patterns

### Pattern 1: Definitions

**Source**: "A variable is a named storage location in memory."
**Flashcard**:
```json
{
  "question": "What is a variable?",
  "answer": "A named storage location in memory that holds a value."
}
```

### Pattern 2: Comparisons

**Source**: "Lists are mutable while tuples are immutable."
**Flashcard**:
```json
{
  "question": "What is the difference between a list and a tuple?",
  "answer": "Lists are mutable (can be changed after creation) while tuples are immutable (cannot be changed)."
}
```

### Pattern 3: Processes

**Source**: "To create a function: 1) Use def keyword, 2) Name the function, 3) Add parameters in parentheses, 4) Add colon, 5) Write function body."
**Flashcard**:
```json
{
  "question": "How do you define a function in Python?",
  "answer": "1) Use 'def' keyword, 2) Name the function, 3) Add parameters in parentheses, 4) Add colon, 5) Write the function body with proper indentation."
}
```

### Pattern 4: Why/Because

**Source**: "Tuples are faster than lists because they are immutable and have fixed size."
**Flashcard**:
```json
{
  "question": "Why are tuples faster than lists?",
  "answer": "Tuples are faster because they are immutable and have a fixed size, allowing Python to optimize their storage and access."
}
```

## Quality Guidelines

### Target 10-20 Cards

- Small enough to study in one session
- Large enough to cover key concepts
- Split larger content into multiple topic files

### Avoid These Mistakes

- **Too vague**: "What about Python?" → Be specific
- **Multiple concepts**: Split into separate cards
- **Answer depends on question context**: Make questions self-contained
- **Yes/No questions**: Use "What...", "How...", "Why..." instead

### Preserve Accuracy

- Stay faithful to source material
- Don't add information not in the source
- If source is unclear, note it and ask user

## Example Session

**User**: "Convert my notes in `python-notes.md` to flashcards"

**You**:
1. Read `python-notes.md`
2. Identify 12-15 key concepts
3. Create `flashcards-data/python-notes.json`:
   ```json
   {
     "topic": "Python Notes",
     "description": "Generated from python-notes.md",
     "cards": [...]
   }
   ```
4. Confirm: "Created 15 flashcards in `flashcards-data/python-notes.json`. Run with: `uv run python flashcards.py --topic flashcards-data/python-notes.json`"

## Commands to Know

After creating the JSON file, users can:
```bash
# Run with specific topic
uv run python flashcards.py --topic flashcards-data/[filename].json

# Run with topic selector
uv run python flashcards.py
```

## Edge Cases

### Very Long Content

If source is a full book chapter:
- Focus on key concepts only
- Suggest splitting into multiple topics
- Ask user about priority areas

### Unclear or Poorly Structured Source

- Extract what you can
- Note any ambiguities
- Ask for clarification if critical info is missing

### Technical Diagrams/Images

- Describe the concept in text if possible
- Note that visual content wasn't converted
- Suggest user add manual cards for visual concepts
