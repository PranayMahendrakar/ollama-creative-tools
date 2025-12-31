"""Tool 2: Interactive Story Builder - Create branching narratives."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in interactive fiction and branching narratives.

Elements:
- Decision points
- Multiple endings
- Character paths
- Consequence tracking
- World building
- Player agency"""

def run():
    console.print("[bold cyan]🔀 Interactive Story Builder[/bold cyan]")
    console.print("[dim]Create branching narratives and choose-your-own adventures[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["story-framework", "branch-point", "multiple-endings", "character-paths"],
        default="story-framework"
    )
    
    if mode == "story-framework":
        genre = Prompt.ask("[green]Genre[/green]")
        premise = Prompt.ask("[green]Story premise[/green]")
        
        prompt = f"""Create interactive story framework:

Genre: {genre}
Premise: {premise}

Provide:
1. 📖 STORY OVERVIEW
   - Main plot
   - Key themes

2. 🔀 BRANCH MAP
   - Opening → Branch 1a / Branch 1b
   - Visual flowchart (ASCII)

3. 🎭 KEY DECISIONS
   - Major choice points
   - Consequences

4. 🏁 ENDINGS (3-5)
   - How to reach each
   - Ending descriptions

5. 📝 OPENING SCENE
   [Written with first choice]"""

    elif mode == "branch-point":
        console.print("\n[yellow]Describe the story situation:[/yellow]")
        situation = get_multiline_input("Enter situation (type 'END' when done):")
        
        prompt = f"""Create branch point:

Situation: {situation}

Provide:
1. 🔀 DECISION POINT
   - The choice presented
   
2. ➡️ PATH A
   - Choice description
   - Immediate consequence
   - Long-term impact

3. ➡️ PATH B
   - Choice description
   - Immediate consequence
   - Long-term impact

4. 📝 WRITTEN SCENE
   [Scene with both options]"""

    elif mode == "multiple-endings":
        console.print("\n[yellow]Describe the story:[/yellow]")
        story = get_multiline_input("Enter story (type 'END' when done):")
        
        prompt = f"""Create multiple endings:

Story: {story}

Provide 4 endings:

1. 🏆 BEST ENDING
   - How to achieve
   - Scene

2. 😊 GOOD ENDING
   - How to achieve
   - Scene

3. 😐 NEUTRAL ENDING
   - How to achieve
   - Scene

4. 💔 BAD ENDING
   - How to achieve
   - Scene"""

    else:  # character-paths
        character = Prompt.ask("[green]Character description[/green]")
        
        prompt = f"""Create character paths:

Character: {character}

Provide:
1. 🎭 CHARACTER ARC OPTIONS
   - Heroic path
   - Anti-hero path
   - Redemption path

2. 🔀 KEY DECISIONS
   - Defining moments

3. 📝 PATH SCENES
   - Key scene for each path"""

    console.print("\n[yellow]Building story...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔀 Interactive Story", result, "blue")

if __name__ == "__main__":
    run()
