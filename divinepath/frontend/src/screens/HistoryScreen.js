import React from 'react';
import { View, Text, FlatList, TouchableOpacity, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function HistoryScreen({ navigation }) {
  const mockHistory = [
    { id: '1', type: 'Tarot', date: 'Today', result: 'The Fool, The Magician' },
    { id: '2', type: 'Crystal', date: 'Yesterday', result: 'Heart, Star, Moon' },
    { id: '3', type: 'Planchette', date: '2 days ago', result: 'Message received' },
  ];

  const renderItem = ({ item }) => (
    <TouchableOpacity style={styles.historyItem}>
      <View style={styles.historyIcon}>
        <Text style={styles.iconEmoji}>
          {item.type === 'Tarot' ? '🎴' : item.type === 'Crystal' ? '🔮' : '👻'}
        </Text>
      </View>
      <View style={styles.historyInfo}>
        <Text style={styles.historyType}>{item.type} Reading</Text>
        <Text style={styles.historyDate}>{item.date}</Text>
        <Text style={styles.historyResult} numberOfLines={1}>{item.result}</Text>
      </View>
      <Text style={styles.chevron}>›</Text>
    </TouchableOpacity>
  );

  return (
    <LinearGradient colors={['#1a1a2e', '#16213e']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.backButton} onPress={() => navigation.goBack()}>← Back</Text>
        <Text style={styles.title}>Reading History</Text>
      </View>

      <FlatList
        data={mockHistory}
        renderItem={renderItem}
        keyExtractor={(item) => item.id}
        contentContainerStyle={styles.listContent}
      />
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
  listContent: { padding: 20 },
  historyItem: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: 'rgba(255,255,255,0.05)',
    borderRadius: 15,
    padding: 15,
    marginBottom: 15,
  },
  historyIcon: {
    width: 50,
    height: 50,
    borderRadius: 25,
    backgroundColor: 'rgba(255,255,255,0.1)',
    justifyContent: 'center',
    alignItems: 'center',
  },
  iconEmoji: { fontSize: 24 },
  historyInfo: { flex: 1, marginLeft: 15 },
  historyType: { color: '#fff', fontSize: 16, fontWeight: 'bold', marginBottom: 3 },
  historyDate: { color: 'rgba(255,255,255,0.6)', fontSize: 12, marginBottom: 3 },
  historyResult: { color: 'rgba(255,255,255,0.8)', fontSize: 14 },
  chevron: { color: 'rgba(255,255,255,0.4)', fontSize: 24 },
});
