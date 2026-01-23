#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                     RALPH HELLO WORLD - The Simplest Loop                     ║
║                                                                               ║
║  This is the "Hello World" of autonomous AI loops. It demonstrates the core  ║
║  concept in ~80 lines: Read task → Ask AI → Mark done → Repeat.              ║
║                                                                               ║
║  The "Ralph Wiggum" philosophy: Don't try to be perfect on the first shot.   ║
║  Instead, loop persistently until the job is done.                           ║
╚═══════════════════════════════════════════════════════════════════════════════╝

WHAT THIS SCRIPT DOES:
    1. Reads a list of tasks from 'tasks.txt'
    2. Finds the first task that isn't marked [DONE]
    3. Sends that task to Claude
    4. Marks the task as [DONE]
    5. Loops back to step 2 until all tasks are complete

REQUIREMENTS:
    pip install anthropic

USAGE:
    export ANTHROPIC_API_KEY="your-key-here"
    python ralph_hello_world.py

WHY "RALPH WIGGUM"?
    Named after the Simpsons character known for oblivious persistence.
    The AI might not get it right the first time, but it keeps trying
    until the job is done. Embrace the loop, not the one-shot.
"""

import os
from typing import List, Tuple, Optional
from anthropic import Anthropic

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION - Keep it simple
# ═══════════════════════════════════════════════════════════════════════════════

TASKS_FILE = "tasks.txt"           # Where we read/write our task list
MODEL = "claude-sonnet-4-20250514"  # The AI model to use
MAX_LOOPS = 10                      # Safety limit: don't loop forever

# ═══════════════════════════════════════════════════════════════════════════════
# THE CORE FUNCTIONS - Each does ONE thing
# ═══════════════════════════════════════════════════════════════════════════════

def read_tasks() -> List[str]:
    """Read all lines from the tasks file."""
    if not os.path.exists(TASKS_FILE):
        print(f"❌ No {TASKS_FILE} found. Create one with tasks to do!")
        return []
    with open(TASKS_FILE, "r") as f:
        return f.readlines()


def find_next_task(lines: List[str]) -> Optional[Tuple[int, str]]:
    """Find the first task that isn't marked [DONE]. Returns (index, task)."""
    for i, line in enumerate(lines):
        line = line.strip()
        if line and not line.startswith("[DONE]") and not line.startswith("#"):
            return (i, line)
    return None  # All tasks complete!


def ask_claude(task: str) -> str:
    """Send a task to Claude and get the response."""
    client = Anthropic()  # Uses ANTHROPIC_API_KEY from environment

    message = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Please complete this task:\n\n{task}\n\nRespond concisely."
        }]
    )
    return message.content[0].text


def mark_task_done(lines: List[str], index: int) -> None:
    """Mark a task as [DONE] and save the file."""
    original = lines[index].strip()
    lines[index] = f"[DONE] {original}\n"
    with open(TASKS_FILE, "w") as f:
        f.writelines(lines)


# ═══════════════════════════════════════════════════════════════════════════════
# THE LOOP - This is where the magic happens
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    """
    The Ralph Loop: Read → Execute → Mark Done → Repeat

    This is the entire philosophy in one function.
    """
    print("🔄 Ralph Loop starting...\n")

    for loop_count in range(1, MAX_LOOPS + 1):
        # STEP 1: Read current state from file
        lines = read_tasks()
        if not lines:
            return

        # STEP 2: Find what needs doing
        next_task = find_next_task(lines)

        if next_task is None:
            # All done! Exit the loop.
            print("✅ All tasks complete!")
            return

        index, task = next_task
        print(f"📋 Loop {loop_count}: Working on → {task}")

        # STEP 3: Ask AI to do the task
        try:
            response = ask_claude(task)
            print(f"🤖 Claude says:\n{response}\n")
        except Exception as e:
            print(f"❌ Error: {e}")
            print("   (In a real Ralph loop, we'd retry. For now, stopping.)")
            return

        # STEP 4: Mark it done and loop back
        mark_task_done(lines, index)
        print(f"✓ Marked complete.\n{'─' * 50}\n")

    # Safety limit reached
    print(f"⚠️  Hit max loops ({MAX_LOOPS}). Stopping to be safe.")


# ═══════════════════════════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    main()
