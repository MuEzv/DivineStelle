#!/usr/bin/env python3
"""
Test script for RAG-enhanced divination system.
Run this to verify the knowledge base and AI integration work correctly.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.services.divination_service import DivinationService
from app.models.database import DivinationType

def test_tarot_reading():
    print("=" * 60)
    print("🔮 Testing Tarot Reading with RAG")
    print("=" * 60)
    
    user_context = {
        "name": "Seeker",
        "zodiac": "Aries",
        "focus_area": "career",
        "question": "What should I focus on in my career today?"
    }
    
    result = DivinationService.perform_reading(
        DivinationType.TAROT,
        "What should I focus on in my career today?",
        user_context=user_context
    )
    
    print(f"\n✓ Cards Drawn: {[c['name'] for c in result['cards']]}")
    print(f"✓ RAG Enhanced: {result.get('is_rag_enhanced', False)}")
    
    if result.get('is_rag_enhanced'):
        print("\n📜 AI-Enhanced Interpretation:")
        print(result.get('rag_enhanced_interpretation', 'N/A')[:500])
    else:
        print("\n📜 Basic Interpretation:")
        print(result.get('full_interpretation', 'N/A')[:500])
    
    return True

def test_crystal_reading():
    print("\n" + "=" * 60)
    print("🔮 Testing Crystal Gazing with RAG")
    print("=" * 60)
    
    user_context = {
        "name": "Seeker",
        "zodiac": "Pisces",
        "focus_area": "love",
        "question": "What energy surrounds my love life?"
    }
    
    result = DivinationService.perform_reading(
        DivinationType.CRYSTAL,
        "What energy surrounds my love life?",
        user_context=user_context
    )
    
    print(f"\n✓ Symbols Seen: {result['symbols']}")
    print(f"✓ RAG Enhanced: {result.get('is_rag_enhanced', False)}")
    
    print("\n📜 Interpretation:")
    print(result.get('rag_enhanced_interpretation') or result.get('full_interpretation', 'N/A')[:500])
    
    return True

def test_planchette_reading():
    print("\n" + "=" * 60)
    print("🔮 Testing Planchette Channeling with RAG")
    print("=" * 60)
    
    user_context = {
        "name": "Seeker",
        "zodiac": "Scorpio",
        "focus_area": "spirituality",
        "question": "What message do the spirits have for me?"
    }
    
    result = DivinationService.perform_reading(
        DivinationType.PLANCHETTE,
        "What message do the spirits have for me?",
        user_context=user_context
    )
    
    print(f"\n✓ Message Received: {result.get('message', 'N/A')[:100]}...")
    print(f"✓ RAG Enhanced: {result.get('is_rag_enhanced', False)}")
    
    print("\n📜 Full Message:")
    print(result.get('rag_enhanced_interpretation') or result.get('full_interpretation', 'N/A')[:500])
    
    return True

def test_knowledge_base():
    print("\n" + "=" * 60)
    print("📚 Testing Knowledge Base Directly")
    print("=" * 60)
    
    from data.knowledge_base import (
        get_tarot_meaning,
        get_crystal_message,
        get_planchette_interpretation,
        TAROT_MAJOR_ARCANA,
        CRYSTAL_MESSAGES,
        PLANCHETTE_SYMBOLS
    )
    
    # Test Tarot KB
    tarot_meaning = get_tarot_meaning("0_fool", "upright", "career")
    print(f"\n✓ Tarot KB - The Fool (career): {tarot_meaning[:100]}...")
    
    # Test Crystal KB
    crystal_msg = get_crystal_message("clarity")
    print(f"✓ Crystal KB - Clarity theme: {crystal_msg['message'][:100]}...")
    
    # Test Planchette KB
    planchette = get_planchette_interpretation("YES")
    print(f"✓ Planchette KB - YES: {planchette['meaning'][:100]}...")
    
    print(f"\n✓ Total Tarot Cards in KB: {len(TAROT_MAJOR_ARCANA)}")
    print(f"✓ Total Crystal Messages in KB: {len(CRYSTAL_MESSAGES)}")
    print(f"✓ Total Planchette Symbols in KB: {len(PLANCHETTE_SYMBOLS)}")
    
    return True

if __name__ == "__main__":
    print("\n✨ DivinePath RAG System Test Suite ✨\n")
    
    try:
        test_knowledge_base()
        test_tarot_reading()
        test_crystal_reading()
        test_planchette_reading()
        
        print("\n" + "=" * 60)
        print("✅ All Tests Passed Successfully!")
        print("=" * 60)
        print("\n💡 Note: RAG enhancement requires LLM_API_KEY to be set.")
        print("   Without it, the system uses fallback templates.\n")
        
    except Exception as e:
        print(f"\n❌ Test Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
