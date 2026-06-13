const API_BASE = import.meta.env.VITE_API_BASE_URL || '/api';

async function parseResponse(response, fallbackMessage) {
  const contentType = response.headers.get('content-type') || '';
  if (!response.ok) {
    let message = fallbackMessage;
    if (contentType.includes('application/json')) {
      const payload = await response.json();
      message = payload.detail || payload.message || message;
    }
    throw new Error(message);
  }

  if (!contentType.includes('application/json')) {
    throw new Error('The API returned a non-JSON response. Check that the backend URL is configured correctly.');
  }

  return response.json();
}

export async function analyzeSymptoms(payload) {
  const response = await fetch(`${API_BASE}/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });

  return parseResponse(response, 'Analysis request failed');
}

