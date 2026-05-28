import axios from 'axios';

const API_BASE_URL = process.env.API_BASE_URL || 'http://localhost:8000/api/v1';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token'); // For web; use AsyncStorage in RN
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Auth API
export const authAPI = {
  register: (data) => api.post('/register', data),
  login: (data) => api.post('/login', data),
  getCurrentUser: () => api.get('/me'),
};

// Draws API
export const drawsAPI = {
  getDailyStatus: () => api.get('/draws/daily-status'),
  performDraw: (data) => api.post('/draws', data),
  getHistory: (limit = 10, offset = 0) => 
    api.get(`/draws?limit=${limit}&offset=${offset}`),
};

// Products API
export const productsAPI = {
  getProducts: () => api.get('/products'),
};

// Hints API
export const hintsAPI = {
  unlock: (data) => api.post('/hints/unlock', data),
  getForDraw: (drawId) => api.get(`/draws/${drawId}/hints`),
};

export default api;
