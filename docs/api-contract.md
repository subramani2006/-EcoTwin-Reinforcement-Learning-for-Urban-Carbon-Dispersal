# EcoTwin API & WebSocket Data Contract

This document defines the shared JSON payload structure streamed over WebSockets (`ws://localhost:8000/ws/simulation`) from the FastAPI backend (SUMO + Ray RLlib) to the React/Deck.gl dashboard.

## Simulation Tick Payload

Each message represents a single simulation step:

```json
{
  "timestamp": 1734975000,
  "step": 120,
  "intersections": [
    {
      "id": "J1",
      "lat": 26.4499,
      "lon": 80.3319,
      "phase": "GREEN_NS",
      "co2_level": 412.5,
      "avg_wait_time_sec": 18.4
    }
  ],
  "vehicles": [
    {
      "id": "veh_001",
      "lat": 26.4502,
      "lon": 80.3321,
      "speed_kmh": 24.5,
      "co2_emission_gps": 1.82
    }
  ],
  "hotspots": [
    {
      "lat": 26.4499,
      "lon": 80.3319,
      "intensity": 0.78
    }
  ],
  "metrics": {
    "total_co2_g": 15420.3,
    "avg_wait_time_sec": 21.7,
    "active_vehicles": 84
  }
}
