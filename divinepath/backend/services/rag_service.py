"""
RAG (Retrieval-Augmented Generation) Service for Divination Interpretations
Combines traditional knowledge base with LLM generation for personalized readings.
"""

import os
from typing import Dict, List, Optional
from data.knowledge_base import (
    get_tarot_meaning, 
    get_crystal_message, 
    get_planchette_interpretation
)

class RAGDivinationService:
    def __init__(self):
        self.llm_api_key = os.getenv("LLM_API_KEY")  # OpenAI, Anthropic, etc.
        self.llm_endpoint = os.getenv("LLM_ENDPOINT", "https://api.openai.com/v1/chat/completions")
        self.model_name = os.getenv("LLM_MODEL", "gpt-4o-mini")
    
    def retrieve_knowledge(self, divination_type: str, result_data: Dict, context: Optional[Dict] = None) -> Dict:
        """
        Retrieve relevant traditional knowledge based on divination result.
        """
        if divination_type == "tarot":
            card_id = result_data.get("card_id")
            position = result_data.get("position", "upright")
            question_context = context.get("context", "general") if context else "general"
            
            traditional_meaning = get_tarot_meaning(card_id, position, question_context)
            card_info = self._get_card_full_info(card_id)
            
            return {
                "type": "tarot",
                "card_name": card_info.get("name") if card_info else "Unknown",
                "traditional_meaning": traditional_meaning,
                "keywords": card_info.get("keywords", []) if card_info else [],
                "position": position,
                "context": question_context
            }
        
        elif divination_type == "crystal":
            theme = context.get("theme") if context else None
            crystal_data = get_crystal_message(theme)
            
            return {
                "type": "crystal",
                "theme": crystal_data.get("theme"),
                "traditional_message": crystal_data.get("message"),
                "traditional_advice": crystal_data.get("advice"),
                "keywords": crystal_data.get("keywords", [])
            }
        
        elif divination_type == "planchette":
            symbol = result_data.get("symbol")
            planchette_data = get_planchette_interpretation(symbol)
            
            return {
                "type": "planchette",
                "symbol": symbol,
                "traditional_meaning": planchette_data.get("meaning"),
                "traditional_interpretation": planchette_data.get("interpretation"),
                "traditional_advice": planchette_data.get("advice")
            }
        
        return {}
    
    def generate_interpretation(self, retrieved_knowledge: Dict, user_context: Dict) -> str:
        """
        Generate a personalized interpretation using LLM + retrieved knowledge.
        """
        prompt = self._build_prompt(retrieved_knowledge, user_context)
        
        # In production, this would call the actual LLM API
        # For now, we'll simulate a response
        return self._call_llm_api(prompt)
    
    def _build_prompt(self, knowledge: Dict, user_context: Dict) -> str:
        """
        Build a detailed prompt for the LLM with retrieved knowledge and user context.
        """
        divination_type = knowledge.get("type")
        
        system_instruction = """
You are a mystical, empathetic, and wise divination interpreter. 
Your role is to provide insightful, personalized, and spiritually meaningful readings.
Tone: Mystical yet accessible, compassionate, empowering, never fear-mongering.
Structure: 
1. Acknowledge the user's situation/question
2. Explain the symbolic meaning of the drawn card/symbol
3. Connect it to their specific life context
4. Offer actionable spiritual advice
5. End with an empowering affirmation
"""
        
        context_str = f"""
User Profile:
- Name: {user_context.get('name', 'Seeker')}
- Zodiac Sign: {user_context.get('zodiac', 'Not specified')}
- Current Focus: {user_context.get('focus_area', 'General life guidance')}
- Question/Intention: {user_context.get('question', 'What guidance do you have for me today?')}
"""
        
        if divination_type == "tarot":
            knowledge_str = f"""
Tarot Card Drawn: {knowledge.get('card_name')}
Position: {knowledge.get('position', 'upright').title()}
Traditional Meaning: {knowledge.get('traditional_meaning')}
Keywords: {', '.join(knowledge.get('keywords', []))}
Context Area: {knowledge.get('context', 'general')}
"""
        elif divination_type == "crystal":
            knowledge_str = f"""
Crystal Vision Theme: {knowledge.get('theme')}
Traditional Message: {knowledge.get('traditional_message')}
Traditional Advice: {knowledge.get('traditional_advice')}
Keywords: {', '.join(knowledge.get('keywords', []))}
"""
        elif divination_type == "planchette":
            knowledge_str = f"""
Planchette Symbol: {knowledge.get('symbol')}
Traditional Meaning: {knowledge.get('traditional_meaning')}
Interpretation: {knowledge.get('traditional_interpretation')}
Advice: {knowledge.get('traditional_advice')}
"""
        
        full_prompt = f"""
{system_instruction}

{context_str}

{knowledge_str}

Generate a personalized, mystical, and empowering divination reading (150-250 words).
"""
        return full_prompt
    
    def _call_llm_api(self, prompt: str) -> str:
        """
        Call the LLM API to generate interpretation.
        In production, implement actual API calls to OpenAI/Anthropic/etc.
        """
        if not self.llm_api_key:
            # Fallback to template-based generation if no API key
            return self._fallback_generation(prompt)
        
        # Implementation for actual API call would go here
        # Example for OpenAI:
        # import openai
        # openai.api_key = self.llm_api_key
        # response = openai.ChatCompletion.create(
        #     model=self.model_name,
        #     messages=[{"role": "user", "content": prompt}],
        #     max_tokens=500,
        #     temperature=0.7
        # )
        # return response.choices[0].message.content
        
        # For demo purposes, return placeholder
        return "[AI-generated interpretation would appear here. Configure LLM_API_KEY to enable.]"
    
    def _fallback_generation(self, prompt: str) -> str:
        """
        Template-based fallback when LLM is not available.
        """
        # Extract key info from prompt for template filling
        return """
✨ **Your Divine Guidance** ✨

The energies surrounding you today speak of transformation and opportunity. 
Trust in the wisdom of the universe as it guides your path.

🔮 **Key Insight**: What appears before you is a mirror of your inner truth.
💫 **Action Step**: Take one small, intentional step toward your intention today.
🌟 **Affirmation**: "I am open to receiving divine guidance and act with confidence."

Remember, the power lies within you. This reading is a tool for reflection.
"""
    
    def _get_card_full_info(self, card_id: str) -> Optional[Dict]:
        """Helper to get full card info from knowledge base."""
        from data.knowledge_base import TAROT_MAJOR_ARCANA
        return TAROT_MAJOR_ARCANA.get(card_id)


# Singleton instance
rag_service = RAGDivinationService()
