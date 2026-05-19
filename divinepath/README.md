# DivinePath - Daily Divination App

🔮 **Your Daily Guidance Through Tarot, Crystal Gazing, and Planchette**

## Project Overview

DivinePath is a mobile divination app that offers users daily fortune readings through three mystical methods:
- **Tarot Cards** - Ancient wisdom through card spreads
- **Crystal Gazing** - Symbolic visions in the crystal ball  
- **Planchette** - Spiritual messages from beyond

## Features

### Core Features
- ✅ 1 free draw per day (resets at midnight)
- ✅ 3 bonus draws for new users
- ✅ Three divination methods with unique animations
- ✅ Detailed interpretations for each reading
- ✅ Hint system for deeper insights (paid unlocks)
- ✅ Reading history tracking
- ✅ Share readings with friends

### Monetization
- 💎 5-tier pricing: $0.99 - $59.99
- 💎 Purchasable extra draws
- 💎 Premium monthly subscription (unlimited)
- 💎 Lifetime access option
- 💎 Paid hint unlocks by category (love, career, health, finance, spirituality)

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Authentication**: JWT tokens
- **Payment**: RevenueCat integration ready
- **ORM**: SQLAlchemy

### Frontend
- **Framework**: React Native with Expo
- **Navigation**: React Navigation
- **State**: Redux Toolkit ready
- **UI**: Custom gradients and animations
- **API Client**: Axios

## Project Structure

```
divinepath/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Config, security, JWT
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── main.py         # App entry point
│   ├── tests/
│   ├── data/               # SQLite database
│   └── requirements.txt
│
├── frontend/               # React Native app
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── screens/        # App screens
│   │   ├── navigation/     # Navigation config
│   │   ├── services/       # API services
│   │   ├── store/          # Redux store
│   │   └── utils/          # Helper functions
│   └── package.json
│
└── DIVINATION_APP_PLAN.md  # Full project plan
```

## Quick Start

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run server
uvicorn app.main:app --reload
```

Backend will be available at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
echo "API_BASE_URL=http://localhost:8000/api/v1" > .env

# Start development server
npm start

# Run on iOS
npm run ios

# Run on Android
npm run android
```

## API Endpoints

### Authentication
- `POST /api/v1/register` - Register new user
- `POST /api/v1/login` - Login and get token
- `GET /api/v1/me` - Get current user

### Draws
- `GET /api/v1/draws/daily-status` - Check daily draw status
- `POST /api/v1/draws` - Perform a divination draw
- `GET /api/v1/draws` - Get user's draw history

### Products & Payments
- `GET /api/v1/products` - Get available products
- `POST /api/v1/hints/unlock` - Unlock a hint

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=sqlite:///./data/divinepath.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
STRIPE_SECRET_KEY=sk_test_xxx
REVENUECAT_API_KEY=your-revenuecat-key
```

### Frontend (.env)
```env
API_BASE_URL=http://localhost:8000/api/v1
```

## Development Status

✅ Project structure created
✅ Backend models and database schema
✅ Divination service with 3 methods
✅ API routes implemented
✅ Frontend screens created
✅ Navigation setup
✅ UI components with gradients

🚧 Next Steps:
- [ ] Connect frontend to backend API
- [ ] Implement actual payment flow
- [ ] Add animations for drawing process
- [ ] Complete remaining screens (Crystal, Planchette interactions)
- [ ] Add Redux state management
- [ ] Implement push notifications
- [ ] Add social sharing
- [ ] Write comprehensive tests

## License

MIT License - For entertainment purposes only

---

**Note**: This app is designed for entertainment purposes only. All readings are randomly generated and should not be used for making important life decisions.
