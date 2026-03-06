import React from 'react';

const SlotCard = ({ slot, onSelect }) => {
  const formatTime = (isoString) => {
    return new Date(isoString).toLocaleTimeString([], { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  const isAvailable = Boolean(slot.is_available);

  return (
    <div 
      className={`slot-card ${isAvailable ? 'available' : 'unavailable'}`}
      onClick={() => isAvailable && onSelect(slot)}
    >
      <div className="slot-time">
        {formatTime(slot.start_time)} - {formatTime(slot.end_time)}
      </div>
      <div className={`slot-status ${isAvailable ? 'status-available' : 'status-booked'}`}>
        {isAvailable ? 'Available' : 'Booked'}
      </div>
    </div>
  );
};

export default SlotCard;
