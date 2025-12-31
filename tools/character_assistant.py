"""Tool 3: Character Development Assistant - Create deep, compelling characters."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in character creation for fiction and media.

Elements:
- Backstory and history
- Psychology and motivation
- Relationships
- Voice and mannerisms
- Arc and growth
- Flaws and strengths"""

def run():
    console.print("[bold cyan]👤 Character Development Assistant[/bold cyan]")
    console.print("[dim]Create deep, compelling characters[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["full-character", "backstory", "character-voice", "relationship-map"],
        default="full-character"
    )
    
    if mode == "full-character":
        role = Prompt.ask("[green]Character role (protagonist, antagonist, etc.)[/green]")
        genre = Prompt.ask("[green]Story genre[/green]")
        
        console.print("\n[dim]Any specific traits or requirements?[/dim]")
        requirements = get_multiline_input("Enter requirements (or 'END' to skip):")
        
        prompt = f"""Create full character profile:

Role: {role}
Genre: {genre}
Requirements: {requirements if requirements.strip() else "None"}

Provide:
1. 📋 BASIC INFO
   - Name, age, appearance
   - Occupation, status

2. 🧠 PSYCHOLOGY
   - Personality type
   - Core beliefs
   - Fears and desires

3. 📖 BACKSTORY
   - Key life events
   - Formative experiences

4. 💪 STRENGTHS & FLAWS
   - What they're good at
   - Fatal flaw

5. 🎭 VOICE & MANNERISMS
   - How they speak
   - Physical habits

6. 📈 CHARACTER ARC
   - Where they start
   - How they change

7. 💬 SAMPLE DIALOGUE
   [3-4 lines showing voice]"""

    elif mode == "backstory":
        character = Prompt.ask("[green]Character name/description[/green]")
        
        prompt = f"""Create detailed backstory for: {character}

1. 👶 EARLY LIFE
   - Family, upbringing

2. 🎓 FORMATIVE YEARS
   - Key events

3. 💔 DEFINING TRAUMA
   - What shaped them

4. 🌟 ACHIEVEMENTS
   - Proud moments

5. 🤫 SECRETS
   - What they hide"""

    elif mode == "character-voice":
        character = Prompt.ask("[green]Character description[/green]")
        
        prompt = f"""Develop character voice for: {character}

1. 🗣️ SPEECH PATTERNS
   - Vocabulary level
   - Accent/dialect
   - Catchphrases

2. 💭 THOUGHT PATTERNS
   - Internal monologue style

3. 📝 DIALOGUE SAMPLES
   - In different situations

4. ✍️ WRITING GUIDE
   - How to write this character"""

    else:  # relationship-map
        main_char = Prompt.ask("[green]Main character[/green]")
        
        prompt = f"""Create relationship map for: {main_char}

1. 👨‍👩‍👧 FAMILY
   - Key relationships

2. 💕 ROMANTIC
   - Past and present

3. 👥 FRIENDS
   - Close allies

4. 😠 ENEMIES
   - Antagonists

5. 🔗 DYNAMICS
   - How relationships interact"""

    console.print("\n[yellow]Developing character...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("👤 Character Profile", result, "green")

if __name__ == "__main__":
    run()
