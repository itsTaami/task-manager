# Lab 7: Ralph Wiggum & Task Manager Kickoff
## Week 7-8 — Autonomous Development Loops

### Overview

Learn the **Ralph Wiggum technique**: autonomous development where Claude iterates on a spec until all tests pass. Then use it to start building your **Task Manager** (Project 1).

### Submission Requirements

To receive **Complete** status, submit:
- GitHub repository link with Task Manager project started
- PROMPT.md, SPEC.md, and IMPLEMENTATION_PLAN.md files
- Phase 1 complete (or significant progress): project structure, Task dataclass, storage utilities

*Note: This is midterm week. You'll continue building in Weeks 9-10.*

### Learning Objectives

- Understand the Ralph Wiggum autonomous development philosophy
- Create PROMPT.md and IMPLEMENTATION_PLAN.md files
- Run an autonomous loop and observe
- Start your Task Manager with AI doing the heavy lifting

### Time: 3 Hours

| Block | Duration | Activity |
|-------|----------|----------|
| Demo | 30 min | Ralph Wiggum in action |
| Setup | 30 min | Create Task Manager spec files |
| Run | 1 hour | Let it build, observe, intervene |
| Reflect | 30 min | Midterm reflection |
| Preview | 15 min | What's coming in Phase 2 |

---

## Part 1: Ralph Wiggum Demo (30 min)

*Watch autonomous development in action:*

### The Philosophy

> "When the destination is knowable and testable, let the agent drive."
> — [ghuntley.com/ralph](https://ghuntley.com/ralph/)

### The Loop

```bash
while true; do
    claude --continue --prompt "Read PROMPT.md and continue"
    sleep 5
done
```

Each iteration:
1. Claude reads PROMPT.md
2. Checks IMPLEMENTATION_PLAN.md for next task
3. Implements ONE item
4. Runs tests
5. Updates the plan
6. Commits if passing
7. Exits (loop restarts)

### When to Use It

| Good for | Not good for |
|----------|--------------|
| Well-defined features | Exploratory work |
| Clear success criteria | Vague requirements |
| Testable outcomes | UI/UX design |
| Spec-driven development | "Make it better" |

---

## Part 2: Set Up Your Task Manager (30 min)

### Create Project Structure

```
task-manager/
├── PROMPT.md              # Instructions for each iteration
├── SPEC.md                # What you're building
├── IMPLEMENTATION_PLAN.md # Checklist of tasks
├── src/                   # Source code (will be created)
└── tests/                 # Tests (will be created)
```

### Write SPEC.md

Describe YOUR Task Manager. Use this template:

```markdown
# Task Manager Specification

## Overview
A CLI task management tool for personal productivity.

## Features
1. Add tasks with title, description, due date, priority
2. List tasks (all, by status, by priority)
3. Mark tasks complete/incomplete
4. Delete tasks
5. Edit tasks
6. Search tasks by keyword

## Technical Details
- Language: Python 3.11+
- Storage: JSON file (tasks.json)
- Interface: CLI using Click library

## CLI Commands
```
task add "Title" [--description "..."] [--due DATE] [--priority high/medium/low]
task list [--status done/todo] [--priority high/medium/low]
task done ID
task delete ID
task edit ID [--title "..."] [--description "..."] [--due DATE] [--priority ...]
task search "keyword"
```

## Data Structure
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "due_date": "2026-02-15",
      "priority": "high",
      "status": "todo",
      "created_at": "2026-02-10T10:00:00",
      "updated_at": "2026-02-10T10:00:00"
    }
  ]
}
```

## Success Criteria
- [ ] All commands work as specified
- [ ] Data persists between runs
- [ ] Invalid input handled gracefully
- [ ] Tests pass
```

**Customize this** for what YOU want your Task Manager to do.

### Write PROMPT.md

```markdown
# Task Manager Development

## Your Mission
Build the task manager described in SPEC.md.

## Each Iteration

1. Read SPEC.md to understand the goal
2. Check IMPLEMENTATION_PLAN.md for the next uncompleted task
3. Implement ONLY that one task
4. Run tests: `pytest tests/ -v`
5. If tests pass:
   - Mark task complete in IMPLEMENTATION_PLAN.md
   - Commit: "feat: [description]"
6. If tests fail:
   - Fix the failing tests
   - Do NOT move on until tests pass
7. Exit when done (loop will restart)

## Constraints

- One task per iteration
- Tests must pass before committing
- Keep changes focused
- If stuck for 2+ iterations on the same task, leave a note and move on

## Quality Standards

- Use type hints
- Handle errors gracefully
- Write docstrings for functions
- Keep functions small and focused
```

### Write IMPLEMENTATION_PLAN.md

```markdown
# Implementation Plan

## Status Key
- [ ] Not started
- [x] Complete

## Phase 1: Setup
- [ ] Initialize project structure
- [ ] Create Task dataclass
- [ ] Set up JSON storage utilities
- [ ] Create basic test structure

## Phase 2: Core Commands
- [ ] Implement `task add`
- [ ] Add tests for `task add`
- [ ] Implement `task list`
- [ ] Add tests for `task list`
- [ ] Implement `task done`
- [ ] Add tests for `task done`

## Phase 3: Additional Commands
- [ ] Implement `task delete`
- [ ] Implement `task edit`
- [ ] Implement `task search`
- [ ] Add tests for remaining commands

## Phase 4: Polish
- [ ] Add error handling for all edge cases
- [ ] Add colored output
- [ ] Add --help documentation

## Progress Log
| Date | Task | Status | Notes |
|------|------|--------|-------|
```

---

## Part 3: Run the Loop (1 hour)

### Start the Loop

**Option A: Manual (recommended for learning)**

Run each iteration yourself:
```bash
claude --continue --prompt "Read PROMPT.md and continue working"
```

Watch what happens. Run again. Repeat.

**Option B: Automated**

```bash
while true; do
    claude --continue --prompt "Read PROMPT.md and continue working"
    echo "--- Press Ctrl+C to stop, or wait 5 seconds ---"
    sleep 5
done
```

### What to Observe

As it runs, watch for:
- Does it pick the right task?
- Does it write tests?
- Does it run tests?
- Does it commit when tests pass?
- Does it update the plan?

### When to Intervene

**Intervene if:**
- Same task fails 3+ times
- It's doing something unexpected
- Tests pass but behavior is wrong
- It skips tasks

**Don't intervene if:**
- Tests fail once (let it fix itself)
- It's slow (Pro subscription limits)
- The code isn't perfect (it'll iterate)

### Goal for Today

Get through **Phase 1 and at least part of Phase 2**:
- [ ] Project structure created
- [ ] Task dataclass exists
- [ ] Storage utilities work
- [ ] `task add` works
- [ ] `task list` works

You'll continue in Week 9.

---

## Part 4: Midterm Reflection (30 min)

### What You've Learned (Weeks 1-8)

| Week | Skill | Confidence (1-5) |
|------|-------|------------------|
| 1 | Basic Claude Code usage | |
| 2 | Effective prompting | |
| 3 | Git commits and history | |
| 4 | Branches and PRs | |
| 5 | Issues and worktrees | |
| 6 | Sub-agents | |
| 7 | Skills and shipping | |
| 8 | Ralph Wiggum loops | |

### Reflection Questions

1. What's been the most useful skill so far?
2. What's been the hardest to learn?
3. How has your prompting changed since Week 1?
4. What project are you most proud of?
5. What do you want to build in Phase 2?

### Class Discussion

- Share one thing you're proud of
- Share one thing you struggled with
- What advice would you give your Week 1 self?

---

## Part 5: Phase 2 Preview (15 min)

### What's Coming

| Week | Project | Focus |
|------|---------|-------|
| 9-10 | Task Manager | CLI app, core CRUD |
| 11-12 | Personal Bot | Telegram/Discord/Slack |
| 13-14 | Desktop/Web App | Tauri or full-stack |
| 15 | Polish | Prepare for presentations |
| 16 | Presentations | Show what you built |

### The Shift

Phase 1: **Learn capabilities** (you did this!)
Phase 2: **Build real projects** (starting now!)

All the skills you learned are tools. Now you use them to build.

---

## Finished Early?

Choose your path:
- [ ] **Keep going**: Let the loop continue building
- [ ] **Add features**: Update SPEC.md with more ideas
- [ ] **Help**: Assist classmates with their setup
- [ ] **Plan**: Sketch out your bot or final project ideas

---

## Submission

**Due:** This is midterm week, no formal submission.

**What you should have:**
- Task Manager project started
- PROMPT.md, SPEC.md, IMPLEMENTATION_PLAN.md files
- At least Phase 1 complete (or in progress)

You'll continue and complete this in Weeks 9-10.

---

## Ralph Wiggum Reference

### The Loop Script

```bash
#!/bin/bash
while true; do
    echo "=== Starting iteration ==="
    claude --continue --prompt "Read PROMPT.md and continue working"
    echo "=== Iteration complete ==="
    sleep 5
done
```

### Troubleshooting

| Problem | Solution |
|---------|----------|
| Stuck on same task | Check if spec is clear |
| Skips tests | Reinforce in PROMPT.md |
| Doesn't update plan | Add explicit instruction |
| Random changes | Make constraints clearer |

### Resources

- [Ralph Wiggum Explained](https://ghuntley.com/ralph/)
- [Claude Code Best Practices](https://www.anthropic.com/engineering/claude-code-best-practices)
