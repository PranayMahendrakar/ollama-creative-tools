#!/usr/bin/env python3
"""Ollama Creative & Media Tools - 15 AI-Powered Creative Assistants"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Podcast Script Developer", "tools.podcast_developer", "Create podcast scripts"),
    2: ("Interactive Story Builder", "tools.story_builder", "Create branching narratives"),
    3: ("Character Development Assistant", "tools.character_assistant", "Create compelling characters"),
    4: ("Social Media Content Calendar", "tools.social_calendar", "Plan social media content"),
    5: ("Photo Essay Theme Generator", "tools.photo_essay", "Create photo essay concepts"),
    6: ("Multimedia Presentation Designer", "tools.presentation_designer", "Design presentations"),
    7: ("Music Theory Exploration Guide", "tools.music_theory", "Learn music theory"),
    8: ("Creative Writing Prompt Generator", "tools.writing_prompts", "Generate writing prompts"),
    9: ("Film Scene Analysis Tool", "tools.film_analysis", "Analyze film techniques"),
    10: ("Visual Design Critique Assistant", "tools.design_critique", "Get design feedback"),
    11: ("Game Narrative Developer", "tools.game_narrative", "Create game stories"),
    12: ("Poetry Style Emulator", "tools.poetry_emulator", "Write different poetry styles"),
    13: ("Digital Art Concept Generator", "tools.art_concept", "Generate art concepts"),
    14: ("Film Festival Submission Advisor", "tools.festival_advisor", "Prepare submissions"),
    15: ("Creative Collaboration Facilitator", "tools.collaboration", "Facilitate teamwork"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit("[bold cyan]🎨 Ollama Creative & Media Tools[/bold cyan]\n[dim]15 AI-Powered Creative Assistants[/dim]", border_style="cyan"))
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=35)
    table.add_column("Description", style="dim")
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    table.add_row("0", "Exit", "Quit")
    console.print(table)

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Keep creating! 🎨[/yellow]")
        sys.exit(0)
    if choice not in TOOLS:
        console.print("[red]Invalid choice.[/red]")
        return
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
    console.print("\n[dim]Press Enter to continue...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
    except:
        console.print("[red]Ollama not running. Run: ollama serve[/red]")
        sys.exit(1)
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
