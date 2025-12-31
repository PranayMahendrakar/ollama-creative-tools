"""Tool 7: Music Theory Exploration Guide - Learn and explore music theory."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert music educator covering theory, composition, and analysis."""

def run():
    console.print("[bold cyan]🎵 Music Theory Exploration Guide[/bold cyan]")
    console.print("[dim]Learn and explore music theory concepts[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-concept", "analyze-progression", "composition-help", "practice-exercises"],
        default="explain-concept"
    )
    
    if mode == "explain-concept":
        concept = Prompt.ask("[green]Music theory concept[/green]")
        level = Prompt.ask("[green]Level[/green]", choices=["beginner", "intermediate", "advanced"], default="beginner")
        
        prompt = f"""Explain music concept: {concept}

Level: {level}

1. 📚 DEFINITION
2. 🎹 HOW IT WORKS
3. 👂 AUDIO EXAMPLES (describe)
4. 🎵 PRACTICAL APPLICATION
5. 📝 EXERCISES"""

    elif mode == "analyze-progression":
        progression = Prompt.ask("[green]Chord progression (e.g., C-Am-F-G)[/green]")
        
        prompt = f"""Analyze chord progression: {progression}

1. 📊 ANALYSIS
   - Roman numerals
   - Key analysis
2. 🎭 EMOTIONAL QUALITY
3. 🎵 SONGS USING THIS
4. 🔄 VARIATIONS"""

    elif mode == "composition-help":
        style = Prompt.ask("[green]Music style/genre[/green]")
        
        prompt = f"""Composition help for {style}:

1. 🎹 COMMON PROGRESSIONS
2. 🥁 RHYTHM PATTERNS
3. 🎸 TYPICAL STRUCTURES
4. 💡 CREATIVE TIPS"""

    else:  # practice-exercises
        topic = Prompt.ask("[green]Topic to practice[/green]", default="general")
        
        prompt = f"""Practice exercises for: {topic}

1. 📝 WRITTEN EXERCISES
2. 👂 EAR TRAINING
3. 🎹 PLAYING EXERCISES
4. ✅ ANSWERS"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎵 Music Theory", result, "blue")

if __name__ == "__main__":
    run()
