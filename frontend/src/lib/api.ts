/** API client with automatic JWT authentication. */

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("token");
}

export interface ApiOptions extends RequestInit {
  requiresAuth?: boolean;
}

export async function api<T = unknown>(
  url: string,
  options: ApiOptions = {}
): Promise<T> {
  const { requiresAuth = true, headers, ...fetchOptions } = options;

  const authHeaders = new Headers(headers);

  if (requiresAuth) {
    const token = getToken();
    if (token) {
      authHeaders.set("Authorization", `Bearer ${token}`);
    }
  }

  const response = await fetch(`${API_URL}${url}`, {
    ...fetchOptions,
    headers: authHeaders,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `API error: ${response.status}`);
  }

  return response.json();
}

/** Task API helpers */
export const taskApi = {
  list: (userId: string, status?: string, sort = "newest") => {
    let url = `/${userId}/tasks?sort=${sort}`;
    if (status && status !== "all") {
      url += `&status=${status}`;
    }
    return api<any[]>(url);
  },

  get: (userId: string, taskId: number) =>
    api<any>(`/${userId}/tasks/${taskId}`),

  create: (userId: string, data: { title: string; description?: string }) =>
    api<any>(`/${userId}/tasks`, {
      method: "POST",
      body: JSON.stringify(data),
      headers: { "Content-Type": "application/json" },
    }),

  update: (userId: string, taskId: number, data: any) =>
    api<any>(`/${userId}/tasks/${taskId}`, {
      method: "PUT",
      body: JSON.stringify(data),
      headers: { "Content-Type": "application/json" },
    }),

  delete: (userId: string, taskId: number) =>
    api<{ message: string }>(`/${userId}/tasks/${taskId}`, {
      method: "DELETE",
    }),

  toggle: (userId: string, taskId: number, completed: boolean) =>
    api<any>(`/${userId}/tasks/${taskId}/complete`, {
      method: "PATCH",
      body: JSON.stringify({ completed }),
      headers: { "Content-Type": "application/json" },
    }),
};

/** Auth API helpers */
export const authApi = {
  signUp: (data: { email: string; password: string; name: string }) =>
    api<any>("/api/users/register", {
      method: "POST",
      body: JSON.stringify(data),
      requiresAuth: false,
    }),

  signIn: (data: { email: string; password: string }) =>
    api<any>("/api/users/signin", {
      method: "POST",
      body: JSON.stringify(data),
      requiresAuth: false,
    }),
};
