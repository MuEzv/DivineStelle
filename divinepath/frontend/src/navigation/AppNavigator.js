import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createStackNavigator } from '@react-navigation/stack';

// Placeholder screens - will be created next
const HomeScreen = () => null;
const TarotScreen = () => null;
const CrystalScreen = () => null;
const PlanchetteScreen = () => null;
const ResultScreen = () => null;
const HistoryScreen = () => null;
const ShopScreen = () => null;
const AuthScreen = () => null;

const Stack = createStackNavigator();

export default function AppNavigator() {
  return (
    <NavigationContainer>
      <Stack.Navigator
        screenOptions={{
          headerShown: false,
        }}
      >
        <Stack.Screen name="Auth" component={AuthScreen} />
        <Stack.Screen name="Home" component={HomeScreen} />
        <Stack.Screen name="Tarot" component={TarotScreen} />
        <Stack.Screen name="Crystal" component={CrystalScreen} />
        <Stack.Screen name="Planchette" component={PlanchetteScreen} />
        <Stack.Screen name="Result" component={ResultScreen} />
        <Stack.Screen name="History" component={HistoryScreen} />
        <Stack.Screen name="Shop" component={ShopScreen} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
