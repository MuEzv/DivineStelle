# DivinePath Backend - Quick Start Guide

## Prerequisites
- Python 3.9+
- Node.js 18+ (for frontend)
- pip or poetry

## Installation

### 1. Setup Virtual Environment
```bash
cd divinepath/backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
```

Edit `.env` file and add your API keys:
- **LLM_API_KEY**: Get from https://platform.openai.com/api-keys (required for AI interpretations)
- **SECRET_KEY**: Generate a random string for JWT signing
- **STRIPE_SECRET_KEY**: Get from https://dashboard.stripe.com/test/apikeys (for payments)

### 4. Initialize Database
```bash
python scripts/init_db.py
```

### 5. Run the Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000
API Documentation: http://localhost:8000/docs

## Testing the RAG System

### Test Basic Divination (without AI)
```bash
curl -X POST "http://localhost:8000/api/v1/draws" \
  -H "Content-Type: application/json" \
  -d '{
    "divination_type": "tarot",
    "question": "What should I focus on today?"
  }'
```

### Test with AI Enhancement (requires LLM_API_KEY)
1. Add your OpenAI API key to `.env`:
   ```
   LLM_API_KEY=sk-your-actual-key-here
   ```

2. Restart the server and make a request with user context:
   The system will automatically use RAG enhancement when:
   - LLM_API_KEY is configured
   - User context is provided (zodiac, question, etc.)

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── routes.py          # API endpoints
│   ├── core/
│   │   ├── config.py          # Configuration
│   │   ├── jwt.py             # JWT utilities
│   │   └── security.py        # Password hashing
│   ├── models/
│   │   └── database.py        # SQLAlchemy models
│   ├── schemas/
│   │   └── schemas.py         # Pydantic schemas
│   ├── services/
│   │   ├── divination_service.py  # Core divination logic
│   │   └── rag_service.py         # RAG AI service (NEW!)
│   └── main.py                # FastAPI app entry
├── data/
│   └── knowledge_base.py      # Traditional meanings database (NEW!)
├── scripts/
│   └── init_db.py             # Database initialization
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

## Key Features Implemented

### 1. Hybrid RAG System
- **Knowledge Base**: Traditional tarot/crystal/planchette meanings
- **AI Enhancement**: Personalized interpretations using LLM
- **Fallback Mode**: Works without API key using templates

### 2. Three Divination Methods
- **Tarot**: 3-card spread with upright/reversed positions
- **Crystal Gazing**: Symbol-based visions
- **Planchette**: Ouija-style spirit messages

### 3. Monetization Ready
- Daily free draw limit (configurable)
- Purchase system for extra draws
- Hint unlocking system
- Stripe integration prepared

### 4. User Personalization
- Zodiac sign tracking
- Question/context storage
- Draw history
- Personalized AI readings

## Configuration Options

### Enable/Disable AI
- Set `LLM_API_KEY=""` to disable AI (uses fallback templates)
- Set `LLM_API_KEY="sk-..."` to enable AI enhancements

### Change AI Model
```
LLM_MODEL="gpt-4o-mini"  # Cost-effective
LLM_MODEL="gpt-4-turbo"  # Higher quality
LLM_MODEL="claude-3-haiku"  # Anthropic alternative
```

### Adjust Free Draws
```
FREE_DRAWS_PER_DAY=1  # Change as needed
NEW_USER_BONUS_DRAWS=3
```

## Next Steps

1. **Expand Knowledge Base**: Add more tarot cards, crystal symbols, and planchette messages in `data/knowledge_base.py`

2. **Test Payment Flow**: 
   - Set up Stripe test mode
   - Implement webhook handlers
   - Test purchase endpoints

3. **Build Frontend**: Connect React Native app to these APIs

4. **Deploy**: 
   - Use Docker for containerization
   - Deploy to AWS/GCP/Azure
   - Set up PostgreSQL for production

## Troubleshooting

### RAG Service Not Loading
- Check if `services/rag_service.py` exists
- Verify imports in `divination_service.py`
- Check console for import errors

### AI Interpretations Not Showing
- Verify `LLM_API_KEY` is set in `.env`
- Check OpenAI API quota
- Look for error messages in server logs

### Database Errors
- Run `python scripts/init_db.py` to recreate tables
- Check `DATABASE_URL` in `.env`

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/register` | Register new user |
| POST | `/api/v1/login` | Login and get token |
| GET | `/api/v1/draws/daily-status` | Check daily draw status |
| POST | `/api/v1/draws` | Perform divination |
| GET | `/api/v1/draws` | Get draw history |
| GET | `/api/v1/products` | List purchase products |
| POST | `/api/v1/hints/unlock` | Unlock hint for reading |

## Support

For issues or questions:
- Check API docs at `/docs`
- Review logs in console
- Verify `.env` configuration
