import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function CrystalScreen({ navigation }) {
  return (
    <LinearGradient colors={['#f093fb', '#f5576c']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.backButton} onPress={() => navigation.goBack()}>← Back</Text>
        <Text style={styles.title}>Crystal Gazing</Text>
      </View>
      
      <View style={styles.content}>
        <Text style={styles.description}>
          Gaze into the crystal and discover the symbols that appear...
        </Text>
        
        <View style={styles.crystalBall}>
          <Text style={styles.crystalIcon}>🔮</Text>
        </View>
        
        <Text style={styles.instruction}>
          Tap the crystal to begin your reading
        </Text>
      </View>
    </LinearGradient>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    padding: 20,
    paddingTop: 60,
    flexDirection: 'row',
    alignItems: 'center',
  },
  backButton: { color: '#fff', fontSize: 18 },
  title: {
    flex: 1,
    textAlign: 'center',
    color: '#fff',
    fontSize: 24,
    fontWeight: 'bold',
  },
  content: {
    flex: 1,
    padding: 20,
    alignItems: 'center',
    justifyContent: 'center',
  },
  description: {
    color: 'rgba(255,255,255,0.9)',
    fontSize: 16,
    textAlign: 'center',
    marginBottom: 40,
  },
  crystalBall: {
    width: 200,
    height: 200,
    borderRadius: 100,
    backgroundColor: 'rgba(255,255,255,0.2)',
    justifyContent: 'center',
    alignItems: 'center',
    borderWidth: 3,
    borderColor: 'rgba(255,255,255,0.4)',
  },
  crystalIcon: { fontSize: 100 },
  instruction: {
    color: '#fff',
    fontSize: 18,
    marginTop: 30,
  },
});
