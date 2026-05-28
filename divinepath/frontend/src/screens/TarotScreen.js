import React from 'react';
import { View, Text, TouchableOpacity, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function TarotScreen({ navigation }) {
  const [isDrawing, setIsDrawing] = React.useState(false);

  const handleDraw = () => {
    setIsDrawing(true);
    // Simulate drawing animation
    setTimeout(() => {
      setIsDrawing(false);
      navigation.navigate('Result', {
        type: 'tarot',
        result: {
          cards: [
            { name: 'The Fool', position: 'upright' },
            { name: 'The Magician', position: 'reversed' },
            { name: 'The High Priestess', position: 'upright' },
          ],
        },
      });
    }, 2000);
  };

  return (
    <LinearGradient colors={['#667eea', '#764ba2']} style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <Text style={styles.backButton}>← Back</Text>
        </TouchableOpacity>
        <Text style={styles.title}>Tarot Reading</Text>
      </View>

      <View style={styles.content}>
        <Text style={styles.description}>
          Focus on your question and draw three cards to reveal your past, present, and future.
        </Text>

        <View style={styles.cardArea}>
          {isDrawing ? (
            <Text style={styles.drawingText}>Shuffling cards...</Text>
          ) : (
            <>
              <View style={styles.cardPlaceholder}>
                <Text style={styles.cardBack}>?</Text>
              </View>
              <View style={styles.cardPlaceholder}>
                <Text style={styles.cardBack}>?</Text>
              </View>
              <View style={styles.cardPlaceholder}>
                <Text style={styles.cardBack}>?</Text>
              </View>
            </>
          )}
        </View>

        <TouchableOpacity
          style={[styles.drawButton, isDrawing && styles.drawButtonDisabled]}
          onPress={handleDraw}
          disabled={isDrawing}
        >
          <Text style={styles.drawButtonText}>
            {isDrawing ? 'Drawing...' : 'Draw Cards'}
          </Text>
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
    flexDirection: 'row',
    alignItems: 'center',
  },
  backButton: {
    color: '#fff',
    fontSize: 18,
  },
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
  },
  description: {
    color: 'rgba(255,255,255,0.9)',
    fontSize: 16,
    textAlign: 'center',
    marginBottom: 40,
    lineHeight: 24,
  },
  cardArea: {
    flexDirection: 'row',
    justifyContent: 'center',
    marginBottom: 40,
  },
  cardPlaceholder: {
    width: 80,
    height: 120,
    backgroundColor: 'rgba(255,255,255,0.2)',
    borderRadius: 10,
    marginHorizontal: 10,
    justifyContent: 'center',
    alignItems: 'center',
    borderWidth: 2,
    borderColor: 'rgba(255,255,255,0.3)',
  },
  cardBack: {
    fontSize: 40,
    color: '#fff',
  },
  drawingText: {
    color: '#fff',
    fontSize: 20,
    fontStyle: 'italic',
  },
  drawButton: {
    backgroundColor: '#fff',
    paddingHorizontal: 50,
    paddingVertical: 15,
    borderRadius: 30,
  },
  drawButtonDisabled: {
    opacity: 0.7,
  },
  drawButtonText: {
    color: '#667eea',
    fontSize: 18,
    fontWeight: 'bold',
  },
});
