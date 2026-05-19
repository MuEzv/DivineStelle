import React, { useState } from 'react';
import { View, Text, TouchableOpacity, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function HomeScreen({ navigation }) {
  const [dailyDrawsRemaining, setDailyDrawsRemaining] = useState(1);

  const divinationMethods = [
    {
      name: 'Tarot',
      description: 'Ancient card wisdom',
      icon: '🎴',
      color: ['#667eea', '#764ba2'],
      screen: 'Tarot',
    },
    {
      name: 'Crystal Gazing',
      description: 'See into the mystic',
      icon: '🔮',
      color: ['#f093fb', '#f5576c'],
      screen: 'Crystal',
    },
    {
      name: 'Planchette',
      description: 'Channel spiritual messages',
      icon: '👻',
      color: ['#4facfe', '#00f2fe'],
      screen: 'Planchette',
    },
  ];

  return (
    <LinearGradient colors={['#1a1a2e', '#16213e']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>DivinePath</Text>
        <Text style={styles.subtitle}>Your Daily Guidance</Text>
        
        <View style={styles.drawsCounter}>
          <Text style={styles.drawsCount}>{dailyDrawsRemaining}</Text>
          <Text style={styles.drawsLabel}>Free Draws Today</Text>
        </View>
      </View>

      <View style={styles.methodsContainer}>
        {divinationMethods.map((method, index) => (
          <TouchableOpacity
            key={index}
            style={styles.methodCard}
            onPress={() => navigation.navigate(method.screen)}
            disabled={dailyDrawsRemaining <= 0}
          >
            <LinearGradient
              colors={method.color}
              start={{ x: 0, y: 0 }}
              end={{ x: 1, y: 1 }}
              style={styles.gradient}
            >
              <Text style={styles.icon}>{method.icon}</Text>
              <Text style={styles.methodName}>{method.name}</Text>
              <Text style={styles.methodDescription}>{method.description}</Text>
            </LinearGradient>
          </TouchableOpacity>
        ))}
      </View>

      <View style={styles.bottomNav}>
        <TouchableOpacity
          style={styles.navButton}
          onPress={() => navigation.navigate('History')}
        >
          <Text style={styles.navButtonText}>📜 History</Text>
        </TouchableOpacity>
        
        <TouchableOpacity
          style={styles.navButton}
          onPress={() => navigation.navigate('Shop')}
        >
          <Text style={styles.navButtonText}>🛒 Shop</Text>
        </TouchableOpacity>
      </View>
    </LinearGradient>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  header: {
    padding: 20,
    paddingTop: 60,
    alignItems: 'center',
  },
  title: {
    fontSize: 36,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 5,
  },
  subtitle: {
    fontSize: 16,
    color: '#a0a0a0',
    marginBottom: 20,
  },
  drawsCounter: {
    backgroundColor: 'rgba(255,255,255,0.1)',
    paddingHorizontal: 30,
    paddingVertical: 15,
    borderRadius: 25,
    alignItems: 'center',
  },
  drawsCount: {
    fontSize: 32,
    fontWeight: 'bold',
    color: '#fff',
  },
  drawsLabel: {
    fontSize: 14,
    color: '#a0a0a0',
  },
  methodsContainer: {
    flex: 1,
    padding: 20,
  },
  methodCard: {
    borderRadius: 20,
    marginBottom: 20,
    overflow: 'hidden',
    elevation: 5,
  },
  gradient: {
    padding: 30,
    alignItems: 'center',
  },
  icon: {
    fontSize: 50,
    marginBottom: 10,
  },
  methodName: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 5,
  },
  methodDescription: {
    fontSize: 14,
    color: 'rgba(255,255,255,0.8)',
  },
  bottomNav: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    padding: 20,
    paddingBottom: 40,
  },
  navButton: {
    backgroundColor: 'rgba(255,255,255,0.1)',
    paddingHorizontal: 30,
    paddingVertical: 15,
    borderRadius: 25,
  },
  navButtonText: {
    color: '#fff',
    fontSize: 16,
  },
});
