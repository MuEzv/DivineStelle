import json
import random
from datetime import datetime
from typing import List, Dict, Optional
import sys
import os

# Add parent directory to path to import services
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app.models.database import DivinationType

# Try to import RAG service, fallback to basic mode if not available
try:
    from services.rag_service import rag_service
    RAG_ENABLED = True
except ImportError:
    RAG_ENABLED = False


class TarotDeck:
    """Tarot card deck with interpretations."""
    
    MAJOR_ARCANA = [
        {"name": "The Fool", "meaning_upright": "New beginnings, innocence, spontaneity", "meaning_reversed": "Recklessness, risk-taking"},
        {"name": "The Magician", "meaning_upright": "Manifestation, resourcefulness, power", "meaning_reversed": "Manipulation, poor planning"},
        {"name": "The High Priestess", "meaning_upright": "Intuition, sacred knowledge, divine feminine", "meaning_reversed": "Secrets, disconnected from intuition"},
        {"name": "The Empress", "meaning_upright": "Femininity, beauty, nature, nurturing", "meaning_reversed": "Creative block, dependence on others"},
        {"name": "The Emperor", "meaning_upright": "Authority, structure, control, fatherhood", "meaning_reversed": "Tyranny, rigidity, coldness"},
        {"name": "The Hierophant", "meaning_upright": "Spiritual wisdom, religious beliefs, tradition", "meaning_reversed": "Personal beliefs, freedom, challenging status quo"},
        {"name": "The Lovers", "meaning_upright": "Love, harmony, relationships, values alignment", "meaning_reversed": "Self-love, disharmony, imbalance"},
        {"name": "The Chariot", "meaning_upright": "Control, willpower, success, action", "meaning_reversed": "Self-discipline, opposition, lack of direction"},
        {"name": "Strength", "meaning_upright": "Strength, courage, persuasion, influence", "meaning_reversed": "Inner strength, self-doubt, low energy"},
        {"name": "The Hermit", "meaning_upright": "Soul-searching, introspection, being alone", "meaning_reversed": "Isolation, loneliness, withdrawal"},
        {"name": "Wheel of Fortune", "meaning_upright": "Good luck, karma, life cycles, destiny", "meaning_reversed": "Bad luck, resistance to change, breaking cycles"},
        {"name": "Justice", "meaning_upright": "Justice, fairness, truth, cause and effect", "meaning_reversed": "Unfairness, lack of accountability, dishonesty"},
        {"name": "The Hanged Man", "meaning_upright": "Pause, surrender, letting go, new perspectives", "meaning_reversed": "Delays, resistance, stalling, indecision"},
        {"name": "Death", "meaning_upright": "Endings, change, transformation, transition", "meaning_reversed": "Resistance to change, personal transformation"},
        {"name": "Temperance", "meaning_upright": "Balance, moderation, patience, purpose", "meaning_reversed": "Imbalance, excess, self-healing"},
        {"name": "The Devil", "meaning_upright": "Shadow self, attachment, addiction, restriction", "meaning_reversed": "Releasing limiting beliefs, exploring dark thoughts"},
        {"name": "The Tower", "meaning_upright": "Sudden change, upheaval, chaos, revelation", "meaning_reversed": "Personal transformation, fear of change"},
        {"name": "The Star", "meaning_upright": "Hope, faith, purpose, renewal, spirituality", "meaning_reversed": "Lack of faith, despair, self-trust"},
        {"name": "The Moon", "meaning_upright": "Illusion, fear, anxiety, subconscious, intuition", "meaning_reversed": "Release of fear, repressed emotion, inner confusion"},
        {"name": "The Sun", "meaning_upright": "Positivity, fun, warmth, success, vitality", "meaning_reversed": "Inner child, feeling down, overly optimistic"},
        {"name": "Judgement", "meaning_upright": "Judgement, rebirth, inner calling, absolution", "meaning_reversed": "Self-doubt, inner critic, ignoring the call"},
        {"name": "The World", "meaning_upright": "Completion, integration, accomplishment, travel", "meaning_reversed": "Seeking personal closure, short-cuts, delays"},
    ]
    
    @classmethod
    def draw_cards(cls, num_cards: int = 3) -> List[Dict]:
        """Draw random tarot cards."""
        drawn = random.sample(cls.MAJOR_ARCANA, min(num_cards, len(cls.MAJOR_ARCANA)))
        result = []
        for card in drawn:
            is_reversed = random.choice([True, False])
            result.append({
                "name": card["name"],
                "position": "reversed" if is_reversed else "upright",
                "meaning": card["meaning_reversed"] if is_reversed else card["meaning_upright"]
            })
        return result
    
    @classmethod
    def interpret_spread(cls, cards: List[Dict], question: Optional[str] = None) -> str:
        """Generate interpretation for a tarot spread."""
        positions = ["Past", "Present", "Future"]
        interpretation_parts = []
        
        for i, card in enumerate(cards):
            position_name = positions[i] if i < len(positions) else f"Card {i+1}"
            interpretation_parts.append(
                f"{position_name}: {card['name']} ({card['position']}) - {card['meaning']}"
            )
        
        overall = cls._generate_overall_meaning(cards, question)
        
        return "\n\n".join(interpretation_parts) + "\n\n" + overall
    
    @staticmethod
    def _generate_overall_meaning(cards: List[Dict], question: Optional[str] = None) -> str:
        """Generate overall meaning from the spread."""
        themes = {
            "new beginnings": ["The Fool", "The Magician", "The Empress"],
            "challenges": ["The Tower", "Death", "The Hanged Man"],
            "relationships": ["The Lovers", "The Empress", "The Emperor"],
            "spirituality": ["The High Priestess", "The Hierophant", "The Hermit"],
            "success": ["The Sun", "The World", "The Chariot"],
        }
        
        card_names = [c["name"] for c in cards]
        dominant_theme = "general guidance"
        
        for theme, theme_cards in themes.items():
            if any(name in card_names for name in theme_cards):
                dominant_theme = theme
                break
        
        if question:
            return f"This reading suggests {dominant_theme} in relation to your question. Pay attention to the interplay between these cards and trust your intuition."
        else:
            return f"The cards reveal themes of {dominant_theme} in your life today. Reflect on how these energies manifest in your current situation."


class CrystalSymbols:
    """Crystal gazing symbols and meanings."""
    
    SYMBOLS = {
        "ring": "A cycle completing or beginning; commitment or union",
        "heart": "Love, compassion, emotional healing",
        "star": "Hope, guidance, spiritual protection",
        "moon": "Intuition, emotions, feminine energy",
        "sun": "Success, vitality, clarity",
        "cloud": "Confusion, uncertainty, hidden matters",
        "bird": "Freedom, news, spiritual message",
        "snake": "Transformation, healing, hidden enemies",
        "tree": "Growth, stability, connection to nature",
        "water": "Emotions, flow, cleansing",
        "fire": "Passion, transformation, energy",
        "mountain": "Obstacles, challenges, stability",
        "key": "Solution, opportunity, access",
        "eye": "Awareness, insight, psychic ability",
        "crossroads": "Decision point, choices, diverging paths",
    }
    
    @classmethod
    def gaze(cls, num_symbols: int = 5) -> List[str]:
        """Simulate crystal gazing and return symbols seen."""
        return random.sample(list(cls.SYMBOLS.keys()), min(num_symbols, len(cls.SYMBOLS)))
    
    @classmethod
    def interpret(cls, symbols: List[str], question: Optional[str] = None) -> str:
        """Interpret crystal gazing symbols."""
        interpretations = [f"• {symbol.capitalize()}: {cls.SYMBOLS[symbol]}" for symbol in symbols]
        
        overall = "The crystal reveals these symbols for you today. "
        if len(symbols) > 3:
            overall += "The combination suggests multiple influences at play. "
        
        if question:
            overall += "Consider how these symbols relate to your question."
        else:
            overall += "Meditate on these images and what they mean for your path forward."
        
        return "\n".join(interpretations) + "\n\n" + overall


class PlanchetteMessages:
    """Planchette/ouija style messages."""
    
    MESSAGE_TEMPLATES = [
        "The spirits suggest patience in all matters today.",
        "A unexpected opportunity will present itself soon.",
        "Trust your instincts when making important decisions.",
        "Someone from your past may reach out unexpectedly.",
        "Focus on self-care and emotional balance.",
        "Financial matters require careful attention now.",
        "Creative energies are heightened; use them wisely.",
        "A difficult conversation needs to happen soon.",
        "Travel or movement is favored in the coming days.",
        "Let go of what no longer serves your highest good.",
        "Partnership and collaboration bring favorable outcomes.",
        "Hidden information will come to light soon.",
        "Your hard work is about to pay off.",
        "Be open to receiving help from others.",
        "A period of rest and reflection is needed.",
    ]
    
    MYSTERIOUS_PHRASES = [
        "The answer lies within...",
        "Watch for signs near water...",
        "Three will become one...",
        "When the moon is full...",
        "What was lost shall be found...",
        "The path divides ahead...",
        "Listen to the whisper, not the shout...",
        "Yesterday's shadow brings tomorrow's light...",
    ]
    
    @classmethod
    def channel(cls, question: Optional[str] = None) -> str:
        """Channel a message through the planchette."""
        main_message = random.choice(cls.MESSAGE_TEMPLATES)
        mysterious = random.choice(cls.MYSTERIOUS_PHRASES)
        
        if question:
            return f"The spirits hear your question... {main_message}\n\n{mysterious}"
        else:
            return f"The spirits have a message for you... {main_message}\n\n{mysterious}"


class DivinationService:
    """Main divination service coordinating all methods with RAG enhancement."""
    
    @staticmethod
    def perform_reading(divination_type: DivinationType, question: Optional[str] = None, user_context: Optional[Dict] = None) -> Dict:
        """Perform a divination reading based on type, enhanced with RAG if available."""
        
        # Base reading generation
        if divination_type == DivinationType.TAROT:
            cards = TarotDeck.draw_cards(3)
            interpretation = TarotDeck.interpret_spread(cards, question)
            
            result_data = {
                "cards": cards,
                "overall_meaning": interpretation.split("\n\n")[-1],
                "keywords": [card["name"] for card in cards],
                "full_interpretation": interpretation,
                "divination_type": "tarot",
                "card_ids": [DivinationService._get_card_id(card["name"]) for card in cards],
                "positions": [card["position"] for card in cards]
            }
        
        elif divination_type == DivinationType.CRYSTAL:
            symbols = CrystalSymbols.gaze(5)
            interpretation = CrystalSymbols.interpret(symbols, question)
            
            result_data = {
                "symbols": symbols,
                "overall_meaning": interpretation.split("\n\n")[-1],
                "keywords": symbols,
                "full_interpretation": interpretation,
                "divination_type": "crystal"
            }
        
        elif divination_type == DivinationType.PLANCHETTE:
            message = PlanchetteMessages.channel(question)
            
            result_data = {
                "message": message,
                "overall_meaning": message.split("\n\n")[0],
                "keywords": ["guidance", "spirits", "message"],
                "full_interpretation": message,
                "divination_type": "planchette"
            }
        
        else:
            raise ValueError(f"Unknown divination type: {divination_type}")
        
        # Enhance with RAG if available and user context provided
        if RAG_ENABLED and user_context:
            try:
                enhanced_interpretation = DivinationService._enhance_with_rag(result_data, user_context)
                result_data["rag_enhanced_interpretation"] = enhanced_interpretation
                result_data["is_rag_enhanced"] = True
            except Exception as e:
                # Fallback to basic interpretation if RAG fails
                result_data["is_rag_enhanced"] = False
                result_data["rag_error"] = str(e)
        else:
            result_data["is_rag_enhanced"] = False
        
        return result_data
    
    @staticmethod
    def _enhance_with_rag(result_data: Dict, user_context: Dict) -> str:
        """Use RAG service to generate enhanced, personalized interpretation."""
        divination_type = result_data.get("divination_type")
        
        # Prepare result data for RAG retrieval
        rag_input = {}
        if divination_type == "tarot":
            rag_input["card_id"] = result_data["card_ids"][0]  # Use first card as primary
            rag_input["position"] = result_data["positions"][0]
        elif divination_type == "crystal":
            rag_input["theme"] = result_data["symbols"][0] if result_data["symbols"] else "general"
        elif divination_type == "planchette":
            rag_input["symbol"] = "YES"  # Simplified for planchette
        
        # Retrieve knowledge and generate interpretation
        retrieved_knowledge = rag_service.retrieve_knowledge(divination_type, rag_input, user_context)
        enhanced_text = rag_service.generate_interpretation(retrieved_knowledge, user_context)
        
        return enhanced_text
    
    @staticmethod
    def _get_card_id(card_name: str) -> str:
        """Convert card name to ID format."""
        card_mapping = {
            "The Fool": "0_fool",
            "The Magician": "1_magician",
            "The High Priestess": "2_high_priestess",
            "The Empress": "3_empress",
            "The Emperor": "4_emperor",
            "The Hierophant": "5_hierophant",
            "The Lovers": "6_lovers",
            "The Chariot": "7_chariot",
            "Strength": "8_strength",
            "The Hermit": "9_hermit",
            "Wheel of Fortune": "10_wheel_of_fortune",
            "Justice": "11_justice",
            "The Hanged Man": "12_hanged_man",
            "Death": "13_death",
            "Temperance": "14_temperance",
            "The Devil": "15_devil",
            "The Tower": "16_tower",
            "The Star": "17_star",
            "The Moon": "18_moon",
            "The Sun": "19_sun",
            "Judgement": "20_judgement",
            "The World": "21_world"
        }
        return card_mapping.get(card_name, "unknown")
    
    @staticmethod
    def get_hint_types() -> List[str]:
        """Return available hint types for deeper interpretation."""
        return ["love", "career", "health", "finance", "spirituality"]
    
    @staticmethod
    def generate_hint(reading_result: Dict, hint_type: str) -> str:
        """Generate a specific hint based on type and reading."""
        hints_db = {
            "love": [
                "Venus influences your romantic sector today.",
                "Open your heart to unexpected connections.",
                "Past relationship patterns may resurface for healing.",
                "Self-love attracts the right partner.",
            ],
            "career": [
                "Professional opportunities align with your skills.",
                "A mentor figure may offer valuable guidance.",
                "Take calculated risks in your career path.",
                "Collaboration brings better results than solo efforts.",
            ],
            "health": [
                "Listen to your body's signals today.",
                "Rest is as important as activity.",
                "Emotional health affects physical wellbeing.",
                "A new wellness practice could benefit you.",
            ],
            "finance": [
                "Unexpected expenses may arise; plan accordingly.",
                "An investment opportunity deserves consideration.",
                "Generosity returns multiplied to you.",
                "Review your financial goals and adjust.",
            ],
            "spirituality": [
                "Meditation reveals hidden insights today.",
                "Your intuition is especially strong now.",
                "Ancient wisdom speaks through synchronicities.",
                "Connect with nature for spiritual renewal.",
            ],
        }
        
        specific_hints = hints_db.get(hint_type, ["Trust the universe's timing."])
        base_hint = random.choice(specific_hints)
        
        # Add personalized touch based on reading
        if "keywords" in reading_result and reading_result["keywords"]:
            keyword = random.choice(reading_result["keywords"])
            base_hint += f" The appearance of '{keyword}' reinforces this message."
        
        return base_hint
