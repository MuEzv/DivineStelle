import React from 'react';
import { View, Text, ScrollView, TouchableOpacity, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function ResultScreen({ route, navigation }) {
  const { type, result } = route.params || {};

  const getHintTypes = () => ['love', 'career', 'health', 'finance', 'spirituality'];

  return (
    <LinearGradient colors={['#1a1a2e', '#16213e']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.backButton} onPress={() => navigation.goBack()}>← Back</Text>
        <Text style={styles.title}>Your Reading</Text>
      </View>

      <ScrollView style={styles.content} showsVerticalScrollIndicator={false}>
        {type === 'tarot' && result?.cards && (
          <View style={styles.cardsContainer}>
            {result.cards.map((card, index) => (
              <View key={index} style={styles.card}>
                <Text style={styles.cardName}>{card.name}</Text>
                <Text style={styles.cardPosition}>{card.position}</Text>
              </View>
            ))}
          </View>
        )}

        <View style={styles.interpretationBox}>
          <Text style={styles.interpretationTitle}>Interpretation</Text>
          <Text style={styles.interpretationText}>
            The cards reveal themes of new beginnings in your life today. 
            Reflect on how these energies manifest in your current situation.
          </Text>
        </View>

        <View style={styles.hintsSection}>
          <Text style={styles.hintsTitle}>Unlock Deeper Insights</Text>
          <Text style={styles.hintsSubtitle}>Get personalized guidance for specific areas</Text>
          
          {getHintTypes().map((hintType) => (
            <TouchableOpacity key={hintType} style={styles.hintButton}>
              <Text style={styles.hintButtonText}>
                🔓 {hintType.charAt(0).toUpperCase() + hintType.slice(1)} Hint
              </Text>
            </TouchableOpacity>
          ))}
        </View>

        <TouchableOpacity
          style={styles.shareButton}
          onPress={() => {}}
        >
          <Text style={styles.shareButtonText}>📤 Share Reading</Text>
        </TouchableOpacity>
      </ScrollView>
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
  content: { flex: 1, padding: 20 },
  cardsContainer: {
    flexDirection: 'row',
    justifyContent: 'center',
    marginBottom: 30,
  },
  card: {
    backgroundColor: 'rgba(255,255,255,0.1)',
    borderRadius: 10,
    padding: 15,
    marginHorizontal: 5,
    alignItems: 'center',
    minWidth: 80,
  },
  cardName: { color: '#fff', fontSize: 14, fontWeight: 'bold', marginBottom: 5 },
  cardPosition: { color: 'rgba(255,255,255,0.7)', fontSize: 12, fontStyle: 'italic' },
  interpretationBox: {
    backgroundColor: 'rgba(255,255,255,0.05)',
    borderRadius: 15,
    padding: 20,
    marginBottom: 30,
  },
  interpretationTitle: {
    color: '#fff',
    fontSize: 20,
    fontWeight: 'bold',
    marginBottom: 15,
  },
  interpretationText: {
    color: 'rgba(255,255,255,0.8)',
    fontSize: 16,
    lineHeight: 24,
  },
  hintsSection: {
    backgroundColor: 'rgba(255,255,255,0.05)',
    borderRadius: 15,
    padding: 20,
    marginBottom: 20,
  },
  hintsTitle: {
    color: '#fff',
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 5,
  },
  hintsSubtitle: {
    color: 'rgba(255,255,255,0.6)',
    fontSize: 14,
    marginBottom: 15,
  },
  hintButton: {
    backgroundColor: 'rgba(255,255,255,0.1)',
    paddingVertical: 12,
    paddingHorizontal: 15,
    borderRadius: 10,
    marginBottom: 10,
  },
  hintButtonText: {
    color: '#fff',
    fontSize: 16,
  },
  shareButton: {
    backgroundColor: 'rgba(255,255,255,0.2)',
    paddingVertical: 15,
    borderRadius: 30,
    alignItems: 'center',
  },
  shareButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
