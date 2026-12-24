# EcoTwin Architecture Overview

**EcoTwin** is a multi-objective Reinforcement Learning system that optimizes urban traffic light phases to balance commute wait times with localized CO2 dispersal.

## System Modules
1. **Simulation Environment (`SUMO`)**
   - Generates the mock city grid, traffic demand routing, and per-vehicle emissions data.
2. **RL Agent (`Ray RLlib` / `OpenAI Gym`)**
   - Uses Proximal Policy Optimization (PPO) with a reward function penalizing both wait times and localized CO2 buildup.
3. **Data API (`FastAPI` & `WebSockets`)**
   - Streams live simulation frames (vehicle positions, intersection phases, carbon hotspots, KPIs) via `ws://localhost:8000/ws/simulation`.
4. **Cityscape Dashboard (`React` & `Deck.gl` / `Leaflet`)**
   - Renders the live city grid, moving vehicles, dynamic CO2 heatmap overlays, and metric charts.

## Planned Repository Layout
- `docs/` — Architecture overview and shared JSON/WebSocket contracts
- `simulation/` — SUMO network configs and route scripts
- `backend/` — FastAPI server, WebSocket streamer, and RL environment
- `frontend/` — React + Vite dashboard with map and heatmap visualization
