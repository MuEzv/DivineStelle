import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function PlanchetteScreen({ navigation }) {
  return (
    <LinearGradient colors={['#4facfe', '#00f2fe']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.backButton} onPress={() => navigation.goBack()}>← Back</Text>
        <Text style={styles.title}>Planchette</Text>
      </View>
      
      <View style={styles.content}>
        <Text style={styles.description}>
          Ask your question and let the spirits guide the planchette...
        </Text>
        
        <View style={styles.planchetteBoard}>
          <Text style={styles.ouijaIcon}>👻</Text>
          <Text style={styles.mysteriousText}>The spirits are listening...</Text>
        </View>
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
  planchetteBoard: {
    width: 250,
    height: 250,
    borderRadius: 125,
    backgroundColor: 'rgba(255,255,255,0.15)',
    justifyContent: 'center',
    alignItems: 'center',
    borderWidth: 3,
    borderColor: 'rgba(255,255,255,0.3)',
  },
  ouijaIcon: { fontSize: 80, marginBottom: 20 },
  mysteriousText: {
    color: '#fff',
    fontSize: 16,
    fontStyle: 'italic',
  },
});
