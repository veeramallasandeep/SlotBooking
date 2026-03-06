const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

/**
 * Helper to standardise Fetch API calls with JSON handling
 */
const fetchClient = async (endpoint, options = {}) => {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers,
        },
    };

    const response = await fetch(`${API_URL}${endpoint}`, { ...defaultOptions, ...options });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || 'API Request failed');
    }

    return data;
};

export const api = {
    getSlots: (date) => fetchClient(`/slots?date=${date}`),

    createBooking: (slotId, userName, userEmail) => fetchClient('/bookings', {
        method: 'POST',
        body: JSON.stringify({
            slot_id: slotId,
            user_name: userName,
            user_email: userEmail
        })
    }),

    getMyBookings: (email) => fetchClient(`/my-bookings?email=${encodeURIComponent(email)}`)
};
