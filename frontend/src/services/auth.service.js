
import api from "./api";

// Register a new user
export const registerUser = async (userData) => {
  const response = await api.post("/auth/register", {
    full_name: userData.fullName.trim(),
    email: userData.email.trim().toLowerCase(),
    password: userData.password,
  });

  return response.data;
};

// Login an existing user
export const loginUser = async (credentials) => {
  const response = await api.post("/auth/login", {
    email: credentials.email.trim().toLowerCase(),
    password: credentials.password,
  });

  return response.data;
};

// Get authenticated user details
export const getCurrentUser = async () => {
  const response = await api.get("/auth/me");

  return response.data;
};

// Logout the current user
export const logoutUser = async () => {
  const response = await api.post("/auth/logout");

  return response.data;
};
