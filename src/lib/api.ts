import axios from "axios";

const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://localhost:5000/api";

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
  withCredentials: false, // We're using Bearer tokens, not cookies
});

// Add auth token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token");
    if (token) {
      // Ensure headers object exists
      if (!config.headers) {
        config.headers = {} as any;
      }
      config.headers.Authorization = `Bearer ${token}`;
      console.log("Request with token:", config.url, "Token exists:", !!token);
    } else {
      console.log("No token found for request:", config.url);
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle response errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem("access_token");
      localStorage.removeItem("user");
      window.location.href = "/auth";
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (data: { email: string; password: string; full_name: string }) =>
    api.post("/auth/register", data),

  login: (data: { email: string; password: string }) =>
    api.post("/auth/login", data),

  getProfile: () => api.get("/auth/profile"),

  updateProfile: (data: { full_name?: string; password?: string }) =>
    api.put("/auth/profile", data),

  verifyToken: () => api.get("/auth/verify"),
};

// Resume API
export const resumeAPI = {
  upload: async (file: File) => {
    console.log(
      "📤 Creating FormData with file:",
      file.name,
      "Size:",
      file.size,
      "Type:",
      file.type
    );
    const formData = new FormData();
    formData.append("file", file);

    // Debug FormData contents
    console.log("📤 FormData entries:");
    for (let pair of formData.entries()) {
      console.log("  -", pair[0], ":", pair[1]);
    }

    // Get token
    const token = localStorage.getItem("access_token");
    console.log("📤 Token for upload:", token ? "exists" : "missing");

    try {
      // Use fetch instead of axios to avoid any header conflicts
      const response = await fetch(`${API_BASE_URL}/resume/upload`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
          // DO NOT set Content-Type - browser will set it with boundary for FormData
        },
        body: formData,
      });

      console.log("📤 Upload response status:", response.status);
      console.log("📤 Upload response headers:", [
        ...response.headers.entries(),
      ]);

      if (!response.ok) {
        const errorText = await response.text();
        console.log("📤 Upload error response:", errorText);
        throw new Error(`HTTP ${response.status}: ${errorText}`);
      }

      const data = await response.json();
      console.log("📤 Upload success:", data);
      return { data };
    } catch (error) {
      console.error("📤 Upload fetch error:", error);
      throw error;
    }
  },

  analyze: (data: { resume_id: number; job_description: string }) =>
    api.post("/resume/analyze", data),

  generate: (data: {
    resume_id: number;
    job_description: string;
    include_recommendations?: boolean;
  }) => api.post("/resume/generate", data),

  downloadGenerated: (filename: string) => {
    const token = localStorage.getItem("access_token");
    return fetch(`${API_BASE_URL}/resume/download/${filename}`, {
      method: "GET",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });
  },

  list: () => api.get("/resume/list"),

  getResume: (resumeId: number) => api.get(`/resume/${resumeId}`),

  deleteResume: (resumeId: number) => api.delete(`/resume/${resumeId}`),

  getOptimization: (optimizationId: number) =>
    api.get(`/resume/optimization/${optimizationId}`),
};

// Health check
export const healthCheck = () => api.get("/health");

export default api;
