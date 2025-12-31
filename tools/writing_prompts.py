"""Tool 8: Creative Writing Prompt Generator - Generate inspiring writing prompts."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a creative writing instructor generating inspiring prompts."""

def run():
    console.print("[bold cyan]✍️ Creative Writing Prompt Generator[/bold cyan]")
    console.print("[dim]Generate inspiring writing prompts[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["random-prompts", "genre-specific", "challenge-prompts", "story-starters"],
        default="random-prompts"
    )
    
    if mode == "random-prompts":
        num = Prompt.ask("[green]Number of prompts[/green]", default="5")
        
        prompt = f"""Generate {num} creative writing prompts:

For each prompt:
1. ✍️ THE PROMPT
2. 💡 POSSIBLE DIRECTIONS
3. 🎯 CHALLENGE ELEMENT"""

    elif mode == "genre-specific":
        genre = Prompt.ask("[green]Genre[/green]",
                          choices=["fantasy", "sci-fi", "romance", "mystery", "horror", "literary"],
                          default="fantasy")
        
        prompt = f"""Generate 5 {genre} writing prompts:

For each:
1. ✍️ PROMPT
2. 🎭 GENRE ELEMENTS TO EXPLORE
3. 💡 TWIST IDEAS"""

    elif mode == "challenge-prompts":
        difficulty = Prompt.ask("[green]Challenge level[/green]",
                               choices=["easy", "medium", "hard"],
                               default="medium")
        
        prompt = f"""Generate {difficulty} writing challenges:

5 PROMPTS with:
1. ✍️ THE CHALLENGE
2. ⏱️ TIME LIMIT
3. 📏 CONSTRAINTS
4. 🎯 GOAL"""

    else:  # story-starters
        prompt = """Generate 5 story starters (opening lines):

For each:
1. 📖 OPENING LINE
2. 💭 WHAT IT SUGGESTS
3. ➡️ WHERE IT COULD GO"""

    console.print("\n[yellow]Generating prompts...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("✍️ Writing Prompts", result, "green")

if __name__ == "__main__":
    run()
