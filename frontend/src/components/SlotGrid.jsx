import React, { useState, useEffect } from 'react';
import SlotCard from './SlotCard';
import BookingModal from './BookingModal';
import { api } from '../api/client';

const SlotGrid = () => {
    const [slots, setSlots] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
    const [selectedSlot, setSelectedSlot] = useState(null);

    useEffect(() => {
        fetchSlots(selectedDate);
    }, [selectedDate]);

    const fetchSlots = async (dateStr) => {
        setLoading(true);
        setError(null);
        try {
            const data = await api.getSlots(dateStr);
            setSlots(data);
        } catch (err) {
            console.error(err);
            setError(err.message || 'Could not load slots. Ensure backend is running.');
            setSlots([]); // clear dummy data
        } finally {
            setLoading(false);
        }
    };

    const handleDateChange = (days) => {
        const current = new Date(selectedDate);
        current.setDate(current.getDate() + days);
        setSelectedDate(current.toISOString().split('T')[0]);
    };

    const handleBookingSubmit = async (slotId, userName, userEmail) => {
        setSelectedSlot(null);

        // 1. Optimistic UI Update
        const previousSlots = [...slots];
        setSlots(slots.map(s =>
            s.id === slotId ? { ...s, is_available: 0 } : s
        ));

        // 2. Perform actual API Call
        try {
            await api.createBooking(slotId, userName, userEmail);
            // Optional: Re-fetch slots to ensure exact sync
            // fetchSlots(selectedDate);
        } catch (err) {
            // 3. Rollback if failed
            console.error('Booking failed:', err);
            alert(`Booking Failed: ${err.message}`);
            setSlots(previousSlots);
        }
    };

    return (
        <div className="slot-grid-container">
            <div className="date-selector">
                <button onClick={() => handleDateChange(-1)}>Previous Day</button>
                <div className="current-date">
                    {new Date(selectedDate).toLocaleDateString(undefined, {
                        weekday: 'long',
                        year: 'numeric',
                        month: 'long',
                        day: 'numeric'
                    })}
                </div>
                <button onClick={() => handleDateChange(1)}>Next Day</button>
            </div>

            {error && <div style={{ color: '#f87171', textAlign: 'center', padding: '1rem' }}>{error}</div>}

            {loading ? (
                <div className="loading-spinner"></div>
            ) : (
                <div className="slots-grid">
                    {slots.length === 0 ? (
                        <p style={{ gridColumn: '1 / -1', textAlign: 'center', color: 'var(--text-muted)' }}>
                            No slots available for this date. Run `python seed.py` in the backend.
                        </p>
                    ) : (
                        slots.map((slot) => (
                            <SlotCard
                                key={slot.id}
                                slot={slot}
                                onSelect={(s) => setSelectedSlot(s)}
                            />
                        ))
                    )}
                </div>
            )}

            {selectedSlot && (
                <BookingModal
                    slot={selectedSlot}
                    onClose={() => setSelectedSlot(null)}
                    onSubmit={handleBookingSubmit}
                />
            )}
        </div>
    );
};

export default SlotGrid;
