# DivinePath Frontend

React Native mobile app for DivinePath divination.

## Setup

```bash
# Install dependencies
npm install

# Start Expo development server
npm start

# Run on iOS simulator
npm run ios

# Run on Android emulator
npm run android
```

## Project Structure

```
frontend/
├── src/
│   ├── components/     # Reusable UI components
│   ├── screens/        # App screens
│   ├── navigation/     # Navigation configuration
│   ├── services/       # API services
│   ├── store/          # Redux state management
│   ├── assets/         # Images, fonts, etc.
│   └── utils/          # Utility functions
└── __tests__/          # Test files
```

## Configuration

Create a `.env` file in the root directory:

```env
API_BASE_URL=http://localhost:8000/api/v1
```

## Features

- **Daily Free Draw**: One free divination per day
- **Three Methods**: Tarot, Crystal Gazing, Planchette
- **Purchase System**: Buy extra draws via in-app purchases
- **Hint System**: Unlock deeper interpretations
- **Draw History**: View past readings
- **User Authentication**: Register and login

## Available Scripts

- `npm start`: Start Expo dev server
- `npm run ios`: Run on iOS
- `npm run android`: Run on Android
- `npm run web`: Run on web browser
- `npm test`: Run tests
