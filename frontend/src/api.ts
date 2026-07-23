const API_BASE_URL = 'http://localhost:8000/api'

export interface ApiResponse {
  status: string;
  message: string;
}

export async function runApiAction (endpoint: string): Promise<ApiResponse> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    method: 'POST',
    headers: {
    'Content-Type' : 'application/json',
    },
  });
  
  if(!response.ok) {
   const errorData = await response.json().catch(() => ({}));
   throw new Error(errorData.detail || `Server error: ${response.status}`);
  }
  
  return response.json();

}

export async function checkBackendHealth(): Promise<boolean> {
  try { 
    const res = await fetch('http://localhost:8000/');
    return res.ok;
  } catch {
    return false;
  }
}

