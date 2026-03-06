import React from 'react'
import SlotGrid from './components/SlotGrid'

function App() {
  return (
    <div className="app-container">
      <header className="header">
        <h1>Slot Booking System</h1>
        <p>Select an available time slot to schedule your appointment.</p>
      </header>

      <main>
        <SlotGrid />
      </main>
    </div>
  )
}

export default App
