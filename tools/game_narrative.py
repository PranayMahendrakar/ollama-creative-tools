"""Tool 11: Game Narrative Developer - Create compelling game stories."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert game writer and narrative designer."""

def run():
    console.print("[bold cyan]🎮 Game Narrative Developer[/bold cyan]")
    console.print("[dim]Create compelling game stories and narratives[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["story-concept", "quest-design", "dialogue-writing", "world-building"],
        default="story-concept"
    )
    
    game_genre = Prompt.ask("[green]Game genre[/green]",
                           choices=["RPG", "adventure", "horror", "sci-fi", "fantasy", "other"],
                           default="RPG")
    
    if mode == "story-concept":
        prompt = f"""Create game story concept for {game_genre}:

1. 📖 PREMISE
2. 🎭 MAIN CHARACTERS
3. 🗺️ SETTING
4. ⚔️ CENTRAL CONFLICT
5. 🔀 PLAYER CHOICES
6. 🏁 POSSIBLE ENDINGS"""

    elif mode == "quest-design":
        quest_type = Prompt.ask("[green]Quest type[/green]", default="main quest")
        
        prompt = f"""Design {quest_type} for {game_genre}:

1. 📋 QUEST OVERVIEW
2. 🎯 OBJECTIVES
3. 🗣️ KEY NPCs
4. 🔀 BRANCHING PATHS
5. 🎁 REWARDS
6. 💬 KEY DIALOGUE"""

    elif mode == "dialogue-writing":
        console.print("\n[yellow]Describe the scene/characters:[/yellow]")
        scene = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Write game dialogue:

Genre: {game_genre}
Scene: {scene}

1. 💬 DIALOGUE TREE
2. 🔀 PLAYER OPTIONS
3. 🎭 CHARACTER VOICES
4. 📝 BRANCHING OUTCOMES"""

    else:  # world-building
        prompt = f"""Build game world for {game_genre}:

1. 🗺️ WORLD OVERVIEW
2. 🏛️ KEY LOCATIONS
3. 👥 FACTIONS
4. 📚 LORE
5. 🔧 GAME MECHANICS INTEGRATION"""

    console.print("\n[yellow]Creating...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎮 Game Narrative", result, "cyan")

if __name__ == "__main__":
    run()
