# DivinePath Backend

Python FastAPI backend for the DivinePath divination app.

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

## Project Structure

```
backend/
├── app/
│   ├── api/          # API routes
│   ├── core/         # Core config and security
│   ├── models/       # Database models
│   ├── schemas/      # Pydantic schemas
│   ├── services/     # Business logic
│   ├── utils/        # Utility functions
│   └── main.py       # Application entry point
├── tests/            # Test files
├── data/             # SQLite database and seed data
└── requirements.txt  # Python dependencies
```

## Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=sqlite:///./data/divinepath.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
STRIPE_SECRET_KEY=sk_test_xxx
REVENUECAT_API_KEY=your-revenuecat-key
```
