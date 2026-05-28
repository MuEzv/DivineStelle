import React from 'react';
import { View, Text, FlatList, TouchableOpacity, StyleSheet } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

export default function ShopScreen({ navigation }) {
  const products = [
    { id: '1', name: '5 Extra Draws', price: '$0.99', draws: 5, popular: false },
    { id: '2', name: '20 Extra Draws', price: '$2.99', draws: 20, popular: true },
    { id: '3', name: '50 Extra Draws', price: '$5.99', draws: 50, popular: false },
    { id: '4', name: 'Premium Monthly', price: '$9.99', draws: 'Unlimited', popular: false },
    { id: '5', name: 'Lifetime Access', price: '$59.99', draws: 'Unlimited', popular: false },
  ];

  const renderItem = ({ item }) => (
    <TouchableOpacity style={[styles.productCard, item.popular && styles.popularCard]}>
      {item.popular && <View style={styles.popularBadge}><Text style={styles.popularText}>POPULAR</Text></View>}
      <View style={styles.productContent}>
        <Text style={styles.productName}>{item.name}</Text>
        <Text style={styles.productDraws}>{item.draws} {typeof item.draws === 'number' ? 'Draws' : ''}</Text>
      </View>
      <View style={styles.priceButton}>
        <Text style={styles.price}>{item.price}</Text>
        <Text style={styles.buyText}>Buy</Text>
      </View>
    </TouchableOpacity>
  );

  return (
    <LinearGradient colors={['#1a1a2e', '#16213e']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.backButton} onPress={() => navigation.goBack()}>← Back</Text>
        <Text style={styles.title}>Shop</Text>
      </View>

      <View style={styles.coinsBanner}>
        <Text style={styles.coinsText}>💎 0 Draws Available</Text>
      </View>

      <FlatList
        data={products}
        renderItem={renderItem}
        keyExtractor={(item) => item.id}
        contentContainerStyle={styles.listContent}
      />

      <View style={styles.restoreContainer}>
        <TouchableOpacity>
          <Text style={styles.restoreText}>Restore Purchases</Text>
        </TouchableOpacity>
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
  coinsBanner: {
    backgroundColor: 'rgba(255,255,255,0.1)',
    marginHorizontal: 20,
    paddingVertical: 15,
    borderRadius: 15,
    alignItems: 'center',
    marginBottom: 20,
  },
  coinsText: { color: '#fff', fontSize: 18, fontWeight: 'bold' },
  listContent: { padding: 20 },
  productCard: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: 'rgba(255,255,255,0.05)',
    borderRadius: 15,
    padding: 20,
    marginBottom: 15,
    borderWidth: 2,
    borderColor: 'transparent',
  },
  popularCard: {
    borderColor: '#f5576c',
    backgroundColor: 'rgba(245,87,108,0.1)',
  },
  popularBadge: {
    position: 'absolute',
    top: -10,
    right: 20,
    backgroundColor: '#f5576c',
    paddingHorizontal: 15,
    paddingVertical: 5,
    borderRadius: 10,
  },
  popularText: { color: '#fff', fontSize: 10, fontWeight: 'bold' },
  productContent: { flex: 1 },
  productName: { color: '#fff', fontSize: 18, fontWeight: 'bold', marginBottom: 5 },
  productDraws: { color: 'rgba(255,255,255,0.7)', fontSize: 14 },
  priceButton: {
    alignItems: 'center',
    backgroundColor: 'rgba(255,255,255,0.2)',
    paddingHorizontal: 20,
    paddingVertical: 10,
    borderRadius: 25,
  },
  price: { color: '#fff', fontSize: 16, fontWeight: 'bold', marginBottom: 3 },
  buyText: { color: 'rgba(255,255,255,0.8)', fontSize: 12 },
  restoreContainer: {
    padding: 20,
    alignItems: 'center',
  },
  restoreText: { color: 'rgba(255,255,255,0.6)', fontSize: 14 },
});
