# Neural Environment

**What happens when neural networks have to survive in a changing world, and in a world with each other?**

A 3D ecosystem simulation where each creature is controlled by its own neural network "brain." The long-term plan is six species (herbivores, predators and mutants with different strengths) forming a food web, where survival decides which behaviors last.

## Progress

| Version | Goal | Status |
|---|---|---|
| **V1** | Build the world: 100×100 tile map with mountains, forest, plains, a lake, and a river connecting them | ✅ Done (July 2026) |
| **V2** | Give one creature (a rabbit) a brain: a PyTorch network that takes in its surroundings and outputs movement decisions | 🟡 In progress. Network built and forward pass working, weights save/load, rabbit spawns |
| V3+ | Hunger/thirst/reproduction, more species, creatures learning from each other | Planned |

## Files

- **`VisEco.py`** – the world generator and 3D visuals (Ursina). I designed the map layout and terrain logic myself. Some of the decorative visuals were AI-assisted.
- **`BI.py`** – the "Simple Brain": a 3-layer PyTorch network (10 inputs → 30 → 20 → 10 outputs) that will control each organism.

## Status

Paused since October 2026 (school and college applications). Next step is connecting the brain's outputs to the rabbit's movement.

## Run it

```bash
pip install -r requirements.txt
python VisEco.py
```

Full design notes (species, food web, open problems): [`NOTES.md`](NOTES.md)
