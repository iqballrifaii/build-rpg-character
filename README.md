# Build RPG Character

A simple Python project that creates RPG-style characters with stat validation and visual stat bars.

## Features

- Character name validation
- Stat type validation
- Minimum and maximum stat limits
- Total stat point validation
- Visual character sheet output using Unicode symbols

## Rules

### Character Name
- Must be a string
- Cannot be empty
- Cannot contain spaces
- Maximum length is 10 characters

### Character Stats
- All stats must be integers
- Minimum value: 1
- Maximum value: 4
- Total points must equal 7

## Example

```python
print(create_character("ren", 4, 2, 1))
```

Output:

```text
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
```

## Project Structure

```text
Build_RPG_Character.py
```

## Concepts Practiced

- Functions
- Parameters
- Conditional statements
- Input validation
- `all()` and `any()`
- String multiplication
- f-strings
- Clean return values

## What I Learned

Through this project I practiced:

- Defensive programming
- Input validation
- Python string formatting
- Writing readable conditional logic
- Building structured function outputs

## Author

Muhammad Iqbal Rifai

Created as a Python learning project.
