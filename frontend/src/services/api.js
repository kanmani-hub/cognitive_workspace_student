
import axios from "axios";

// Keep access token in memory
let accessToken = null;

// Update or clear authentication token
export const setAuthToken = (token) => {
  accessToken = token;
};

// Create Axios instance
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  headers: {
    "Content-Type": "application/json",
  },
  timeout: 10000,
});

// Attach token to protected API requests
api.interceptors.request.use((config) => {
  if (accessToken) {
    config.headers.Authorization = `Bearer ${accessToken}`;
  }

  return config;
});

export default api;

