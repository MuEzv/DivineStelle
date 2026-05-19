"""
Divination Knowledge Base - Traditional Meanings
This module contains the structured knowledge base for Tarot, Crystal Gazing, and Planchette.
In a production environment, this would be loaded from a database or JSON files.
"""

TAROT_MAJOR_ARCANA = {
    "0_fool": {
        "name": "The Fool",
        "keywords": ["new beginnings", "innocence", "spontaneity", "free spirit"],
        "upright_meaning": "New beginnings, optimism, trust in life, spontaneity.",
        "reversed_meaning": "Recklessness, risk-taking, holding back, fear of unknown.",
        "love": "A new relationship full of potential, or taking a leap of faith in love.",
        "career": "Starting a new job, entrepreneurial venture, or creative project.",
        "advice": "Embrace the unknown with an open heart. Trust your instincts."
    },
    "1_magician": {
        "name": "The Magician",
        "keywords": ["manifestation", "resourcefulness", "power", "inspired action"],
        "upright_meaning": "Manifestation, resourcefulness, power, inspired action.",
        "reversed_meaning": "Manipulation, poor planning, untapped talents.",
        "love": "Creating the relationship you desire through clear intention.",
        "career": "Using your skills to manifest success. A time of high productivity.",
        "advice": "You have all the tools you need. Focus your will and act."
    },
    "2_high_priestess": {
        "name": "The High Priestess",
        "keywords": ["intuition", "sacred knowledge", "divine feminine", "subconscious"],
        "upright_meaning": "Intuition, sacred knowledge, divine feminine, the subconscious mind.",
        "reversed_meaning": "Secrets, disconnected from intuition, withdrawal and silence.",
        "love": "Trust your intuition about a partner. A mysterious attraction.",
        "career": "Listen to your gut feelings about a work situation. Hidden information.",
        "advice": "Look within. The answers you seek are already inside you."
    },
    # ... (More cards would be added here)
}

CRYSTAL_MESSAGES = [
    {
        "theme": "Clarity",
        "message": "The mists are clearing. What was once confusing is now coming into focus.",
        "advice": "Trust what you see clearly now. Make decisions based on this new vision.",
        "keywords": ["clarity", "vision", "truth", "focus"]
    },
    {
        "theme": "Protection",
        "message": "A shield of light surrounds you. Negative energies cannot penetrate your aura.",
        "advice": "Feel safe and secure. You are protected as you move forward.",
        "keywords": ["protection", "safety", "shield", "aura"]
    },
    {
        "theme": "Abundance",
        "message": "The universe is conspiring to bring you prosperity in all forms.",
        "advice": "Open your hands to receive. Be grateful for what is already yours.",
        "keywords": ["abundance", "prosperity", "wealth", "gratitude"]
    },
    # ... (More messages)
]

PLANCHETTE_SYMBOLS = {
    "YES": {
        "meaning": "Affirmation and positive movement.",
        "interpretation": "The spirits confirm your path. Move forward with confidence.",
        "advice": "Trust this green light. Take action on your intentions."
    },
    "NO": {
        "meaning": "Negation or redirection.",
        "interpretation": "This path may not be right for you at this time.",
        "advice": "Pause and reconsider. Look for alternative routes."
    },
    "MAYBE": {
        "meaning": "Uncertainty or conditional outcome.",
        "interpretation": "The answer depends on variables yet to be determined.",
        "advice": "Gather more information before proceeding. Patience is key."
    },
    "SEEK": {
        "meaning": "Search for deeper truth.",
        "interpretation": "The surface answer is not enough. Dig deeper.",
        "advice": "Ask a more specific question or meditate on the underlying issue."
    }
}

def get_tarot_meaning(card_id, position="upright", context=None):
    """Retrieve tarot meaning with optional context filtering."""
    card_data = TAROT_MAJOR_ARCANA.get(card_id)
    if not card_data:
        return None
    
    base_meaning = card_data.get("reversed_meaning" if position == "reversed" else "upright_meaning")
    
    # Context-specific interpretation
    if context and context in card_data:
        return f"{base_meaning} In matters of {context}: {card_data[context]}"
    
    return base_meaning

def get_crystal_message(theme=None):
    """Get a crystal gazing message, optionally filtered by theme."""
    import random
    if theme:
        matches = [m for m in CRYSTAL_MESSAGES if theme.lower() in [k.lower() for k in m['keywords']]]
        if matches:
            return random.choice(matches)
    return random.choice(CRYSTAL_MESSAGES)

def get_planchette_interpretation(symbol):
    """Get interpretation for a planchette symbol."""
    return PLANCHETTE_SYMBOLS.get(symbol, {
        "meaning": "Unknown symbol.",
        "interpretation": "The message is unclear. Try focusing your question again.",
        "advice": "Relax and clear your mind before asking again."
    })
