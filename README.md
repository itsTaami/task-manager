# Task Manager

A beautiful CLI task management tool for personal productivity, built with Python and Click.

## Features

- ✨ Add tasks with title, description, due date, and priority
- 📋 List tasks with filtering by status and priority
- ✅ Mark tasks as complete
- ✏️ Edit task details
- 🔍 Search tasks by keyword
- 🗑️ Delete tasks with confirmation
- 📊 View task statistics and completion rate
- 🧹 Clear all completed tasks
- 🎨 Colored output for better visibility
- 💾 JSON-based storage for data persistence
- 🛡️ Robust error handling for corrupted data

## Installation

1. Clone the repository:
```bash
cd task-manager
```

2. Install in development mode:
```bash
pip install -e .
```

3. Verify installation:
```bash
task --version
```

## Usage

### Add a Task

```bash
# Simple task
task add "Buy groceries"

# Task with all options
task add "Submit report" --description "Q1 financial report" --due 2026-03-20 --priority high

# Using short flags
task add "Team meeting" -d "Discuss project timeline" -p high
```

### List Tasks

```bash
# List all tasks
task list

# Filter by status
task list --status todo
task list --status done

# Filter by priority
task list --priority high

# Combine filters
task list --status todo --priority high
```

### Mark Task as Done

```bash
task done 1
```

### Edit a Task

```bash
# Edit title
task edit 1 --title "New title"

# Edit multiple fields
task edit 2 --priority high --due 2026-03-25 -d "Updated description"
```

### Search Tasks

```bash
# Search in titles and descriptions
task search groceries
task search "meeting notes"
```

### Delete a Task

```bash
# With confirmation prompt
task delete 1

# Skip confirmation
task delete 1 --yes
task delete 1 -y
```

### View Statistics

```bash
# Show task statistics and completion rate
task stats
```

### Clear Completed Tasks

```bash
# Clear all completed tasks with confirmation
task clear

# Clear without confirmation
task clear --yes
```

### Get Help

```bash
# General help
task --help

# Command-specific help
task add --help
task list --help
```

## Data Storage

Tasks are stored in `tasks.json` in the current directory. The file is created automatically when you add your first task.

## Project Structure

```
task-manager/
├── src/
│   └── task_manager/
│       ├── __init__.py      # Package initialization
│       ├── cli.py           # CLI commands
│       ├── models.py        # Task dataclass
│       └── storage.py       # JSON storage utilities
├── tests/
│   ├── test_cli.py          # CLI tests
│   ├── test_models.py       # Model tests
│   ├── test_storage.py      # Storage tests
│   └── test_structure.py    # Structure tests
├── SPEC.md                  # Project specification
├── PROMPT.md                # Development instructions
├── IMPLEMENTATION_PLAN.md   # Task checklist
├── setup.py                 # Package configuration
├── requirements.txt         # Dependencies
└── README.md               # This file
```

## Development

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_cli.py -v

# Run with coverage
pytest tests/ --cov=task_manager
```

### Code Quality

- Type hints used throughout
- Comprehensive error handling
- Docstrings for all functions
- 61 tests with 100% passing
- Graceful handling of corrupted JSON files

## Technology Stack

- **Python 3.11+**: Modern Python features
- **Click**: Beautiful command-line interface
- **pytest**: Comprehensive testing framework
- **JSON**: Simple, portable data storage

## Roadmap

Future enhancements:
- [ ] Task recurrence (daily, weekly, monthly)
- [ ] Tags and categories
- [ ] Export to CSV/Excel
- [ ] Task statistics and reports
- [ ] Multiple task lists (projects)
- [ ] Reminders and notifications

## License

This project was created as part of a programming course learning autonomous development with AI.

## Acknowledgments

Built using the Ralph Wiggum autonomous development technique, demonstrating iterative AI-assisted development with clear specifications and test-driven development.
