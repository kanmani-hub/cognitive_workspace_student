
import {
  createContext,
  useContext,
  useState,
} from "react";

import {
  registerUser,
  loginUser,
  getCurrentUser,
  logoutUser,
} from "../services/auth.service";

import { setAuthToken } from "../services/api";

// Create authentication context
const AuthContext = createContext(null);

// Authentication provider
export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);

  // Register a new user
  const register = async (userData) => {
    return await registerUser(userData);
  };

  // Login an existing user
  const login = async (credentials) => {
    const response = await loginUser(credentials);

    if (!response?.access_token) {
      throw new Error("Login response does not contain an access token.");
    }

    setAuthToken(response.access_token);

    const currentUser =
      response.user || await getCurrentUser();

    setUser(currentUser);

    return currentUser;
  };

  // Logout the current user
  const logout = async () => {
    try {
      await logoutUser();
    } finally {
      setAuthToken(null);
      setUser(null);
    }
  };

  const value = {
    user,
    isAuthenticated: Boolean(user),
    register,
    login,
    logout,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook to access authentication context
export function useAuth() {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error("useAuth must be used inside AuthProvider");
  }

  return context;
}
