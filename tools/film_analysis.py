"""Tool 9: Film Scene Analysis Tool - Analyze film techniques and scenes."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a film studies expert analyzing cinematography, direction, and storytelling."""

def run():
    console.print("[bold cyan]🎬 Film Scene Analysis Tool[/bold cyan]")
    console.print("[dim]Analyze film techniques and scenes[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-scene", "technique-study", "compare-styles", "learn-filmmaking"],
        default="analyze-scene"
    )
    
    if mode == "analyze-scene":
        console.print("\n[yellow]Describe the scene to analyze:[/yellow]")
        scene = get_multiline_input("Enter scene (type 'END' when done):")
        
        prompt = f"""Analyze this film scene:

{scene}

1. 🎥 CINEMATOGRAPHY
   - Shot types, camera movement
2. 🎨 VISUAL COMPOSITION
   - Framing, lighting, color
3. ✂️ EDITING
   - Cuts, pacing
4. 🎵 SOUND DESIGN
   - Music, effects
5. 📖 NARRATIVE
   - Story purpose
6. 🎭 ACTING
   - Performance choices"""

    elif mode == "technique-study":
        technique = Prompt.ask("[green]Film technique to study[/green]")
        
        prompt = f"""Study film technique: {technique}

1. 📚 DEFINITION
2. 🎬 HOW IT'S DONE
3. 🎯 WHEN TO USE
4. 🎥 FAMOUS EXAMPLES
5. 💡 TIPS FOR CREATORS"""

    elif mode == "compare-styles":
        director1 = Prompt.ask("[green]First director/film[/green]")
        director2 = Prompt.ask("[green]Second director/film[/green]")
        
        prompt = f"""Compare: {director1} vs {director2}

1. 🎥 VISUAL STYLE
2. 📖 STORYTELLING
3. ✂️ EDITING
4. 🎵 SOUND
5. 🎭 THEMES"""

    else:  # learn-filmmaking
        prompt = """Filmmaking fundamentals:

1. 🎥 CAMERA BASICS
2. 💡 LIGHTING
3. ✂️ EDITING
4. 🎵 SOUND
5. 📖 STORYTELLING"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎬 Film Analysis", result, "yellow")

if __name__ == "__main__":
    run()
