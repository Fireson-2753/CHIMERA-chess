
<div align="center">

<img src="logo.png" width="280" alt="CHIMERA Logo">

# C H I M E R A

### MULTI-ENGINE CHESS SYSTEM

**Eight minds. One board. One decision.**

![Version](https://img.shields.io/badge/VERSION-0.4.0_ALPHA-8B5CF6?style=for-the-badge)
![Platform](https://img.shields.io/badge/PLATFORM-WINDOWS_X64-0078D6?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/STATUS-EXPERIMENTAL-orange?style=for-the-badge)
![Architecture](https://img.shields.io/badge/ARCHITECTURE-MULTI_ENGINE-8B5CF6?style=for-the-badge)

---

*Why rely on one mind when you can build a council?*

[Download](../../releases) · [Report a Bug](../../issues) · [Source Code](../../)

</div>

---

## 01 // WHAT IS CHIMERA?

CHIMERA is an experimental multi-engine chess system developed by **SyntaxError Interactive**.

Traditional chess engines rely on their own search algorithms and evaluation systems.

CHIMERA explores a different approach.

Multiple independent chess engines analyze the same position, propose moves, evaluate competing decisions, and participate in a collective decision-making process.

The objective is not simply to combine engines.

The objective is to investigate whether multiple independent chess intelligences can produce better decisions together.

> Different architectures.
> Different evaluations.
> One final decision.

---

## 02 // THE COUNCIL

CHIMERA supports a council of up to eight independent chess engines.

| ID | Engine | Role | Status |
|:---:|---|---|---|
| 001 | Stockfish | Primary analysis | Integrated |
| 002 | Leela Chess Zero | Neural evaluation | Integrated |
| 003 | Ethereal | Independent analysis | Integrated |
| 004 | Koivisto | Strategic evaluation | Integrated |
| 005 | RubiChess | Alternative search | Integrated |
| 006 | PlentyChess | Candidate analysis | Integrated |
| 007 | Arasan | Additional evaluation | Integrated |
| 008 | Berserk | Reserved council member | Pending review |

Each engine operates independently.

No engine has absolute authority over the final decision.

---

## 03 // SYSTEM ARCHITECTURE

```mermaid
flowchart TD
    A[Chess Position] --> B[CHIMERA CORE]

    B --> SF[Stockfish]
    B --> LC[Lc0]
    B --> ET[Ethereal]
    B --> KO[Koivisto]
    B --> RU[RubiChess]
    B --> PL[PlentyChess]
    B --> AR[Arasan]
    B -. Reserved .-> BE[Berserk]

    SF --> C[Candidate Collection]
    LC --> C
    ET --> C
    KO --> C
    RU --> C
    PL --> C
    AR --> C
    BE -.-> C

    C --> D[Weighted Shortlist]
    D --> E[Cross-Engine Evaluation]
    E --> F[Score Normalization]
    F --> G[Collective Synthesis]
    G --> H[FINAL DECISION]

    style B fill:#8b5cf6,color:#fff
    style G fill:#8b5cf6,color:#fff
    style H fill:#111111,color:#fff,stroke:#8b5cf6
```

### PHASE I — PROPOSALS

Each active engine independently analyzes the current board position and proposes a move.

### PHASE II — SHORTLIST

Candidate moves are ranked according to weighted engine support.

Up to three candidates advance to the next phase.

### PHASE III — CROSS-EVALUATION

The active engines evaluate the shortlisted candidates.

An engine can evaluate a move proposed by another engine.

### PHASE IV — SYNTHESIS

The evaluations are normalized and combined through a weighted scoring system.

The highest-ranked candidate becomes CHIMERA's final move.

When all valid proposals agree, CHIMERA can skip the cross-evaluation phase.

---

## 04 // THINKING MODES

| Mode | Search Budget | Purpose |
|---|:---:|---|
| FAST | 6s | Testing and debugging |
| NORMAL | 15s | Standard analysis |
| COMPETITIVE | 30s | Extended deliberation |
| BOSS RUSH | 60s | High-budget challenges |

Search budgets are approximate and do not represent strict execution deadlines.

---

## 05 // THE DELIBERATION

Example output from an early CHIMERA prototype:

```text
=== CHIMERA DELIBERATION ===

[Stockfish]
Move: Nc6
Evaluation: -18
Depth: 24
Weight: 5

[Lc0]
Move: Nf6
Evaluation: -22
Depth: 10
Weight: 3

[Ethereal]
Move: Nc6
Evaluation: -24
Depth: 20
Weight: 2

=== VOTING RESULTS ===

Nc6: 7.0 points
Nf6: 3.0 points

[CHIMERA] Nc6
```

The current architecture extends this prototype with cross-engine evaluation and normalized collective scoring.

---

## 06 // FEATURES

- Multi-engine UCI integration.
- Independent move proposals.
- Weighted candidate selection.
- Cross-engine position evaluation.
- Score normalization.
- Configurable thinking budgets.
- Engine participation statistics.
- Engine error handling.
- Configurable hash allocation.
- SAN and UCI move input.
- FEN position display.
- Legal move validation.
- Automatic PGN export.
- Windows standalone executable.

---

## 07 // INSTALLATION

### Windows executable

1. Visit the Releases page.
2. Download the latest available release.
3. Extract the archive.
4. Ensure the required engines are installed.
5. Launch `CHIMERA.exe`.
6. Select a side and thinking mode.

**CHIMERA requires external chess engines.**

The standalone executable includes the Python application, but it does not automatically replace the external engine dependencies.

### Running from source

```bash
git clone https://github.com/Fireson-2753/Chimera-chess.git
cd Chimera-chess
pip install python-chess
python main.py
```

Install the required engine executables before launching the application.

### Directory structure

```text
CHIMERA/
|
|-- CHIMERA.exe
|-- core.py
|-- main.py
|-- logo.png
|-- logo.ico
|
|-- engines/
|   |-- stockfish/
|   |-- lc0/
|   |-- ethereal/
|   |-- koivisto/
|   |-- rubichess/
|   |-- plentychess/
|   |-- arasan/
|   `-- berserk/
|
`-- matches/
```

Some engines require additional neural network files or runtime libraries.

---

## 08 // ARENA COMMANDS

| Command | Description |
|---|---|
| `e4` | Submit a SAN move |
| `e2e4` | Submit a UCI move |
| `legal` | Display legal moves |
| `fen` | Display current FEN |
| `stats` | Display council statistics |
| `quit` | End and save the match |

---

## 09 // OPERATION: DEFEAT MITTENS

> It started with a cat.

CHIMERA's unofficial boss rush is a series of challenges against increasingly difficult chess opponents.

| Stage | Opponent | Status |
|:---:|---|---|
| 01 | Witty Alien | Pending |
| 02 | Levy Bot | Pending |
| 03 | Hikaru Bot | Pending |
| 04 | Magnus Bot | Pending |
| 05 | MITTENS | Pending |
| 06 | STOCKFISH | Final challenge |

All results will be documented as the project progresses.

The human-player stages refer to bot counterparts, not the actual players.

Engine-assisted play must only take place in environments where it is explicitly permitted.

---

## 10 // PERFORMANCE & RESEARCH

CHIMERA is an experimental research project.

Combining multiple strong chess engines does not automatically produce a stronger chess engine.

Potential challenges include:

- Conflicting evaluation scales.
- Reduced search depth per engine.
- Computational overhead.
- Memory consumption.
- Correlated engine decisions.
- Suboptimal weighting.
- Incorrect collective decisions.

Future benchmarks will compare CHIMERA against individual engines under controlled computational budgets.

**No official Elo rating has been established.**

**Superiority over Stockfish has not been demonstrated.**

We believe results should speak louder than marketing.

---

## 11 // DEVELOPMENT ROADMAP

### V0.4 — THE COUNCIL

- [x] Multi-engine architecture
- [x] Weighted decision system
- [x] Cross-engine evaluation
- [x] Terminal arena
- [x] PGN export
- [x] Windows executable
- [ ] Complete council validation

### V0.5 — THE INTERFACE

- [ ] Graphical user interface
- [ ] Interactive chessboard
- [ ] Live engine evaluations
- [ ] Visual deliberation panel

### V0.6 — THE EXPERIMENT

- [ ] Automated engine tournaments
- [ ] Performance benchmarks
- [ ] Memory optimization
- [ ] Dynamic engine weighting

### V0.7 — THE PROTOCOL

- [ ] CHIMERA UCI interface
- [ ] External chess GUI compatibility
- [ ] Advanced configuration system

### V1.0 — THE SYNTHESIS

- [ ] Stable public release
- [ ] Comprehensive documentation
- [ ] Reproducible benchmarks
- [ ] Published performance results

---

## 12 // THIRD-PARTY PROJECTS

CHIMERA would not exist without the work of the chess engine development community.

- [Stockfish](https://github.com/official-stockfish/Stockfish)
- [Leela Chess Zero](https://github.com/LeelaChessZero/lc0)
- [Ethereal](https://github.com/AndyGrant/Ethereal)
- [Koivisto](https://github.com/Luecx/Koivisto)
- [RubiChess](https://github.com/Matthies/RubiChess)
- [PlentyChess](https://github.com/Yoshie2000/PlentyChess)
- [Arasan](https://github.com/jdart1/arasan-chess)
- [Berserk](https://github.com/jhonnold/berserk)
- [python-chess](https://github.com/niklasf/python-chess)

CHIMERA does not claim ownership of these engines.

All third-party projects remain the property of their respective contributors and are subject to their respective licenses.

Redistributed components must comply with their applicable license requirements.

---

## 13 // CONTRIBUTING

Contributions, experiments, bug reports, and technical discussions are welcome.

Potential areas of contribution include:

- Search optimization.
- Evaluation normalization.
- Engine communication.
- Benchmarking.
- Memory management.
- Interface development.

---

## 14 // LICENSE

See the repository's LICENSE file for the licensing terms of CHIMERA.

Third-party components retain their respective licenses.

---

<div align="center">

<img src="logo.png" width="100" alt="CHIMERA">

## THE COUNCIL IS ONLINE.

**EIGHT MINDS. ONE BOARD. ONE DECISION.**

Developed by **SyntaxError Interactive**

2026

---

*The cat was only the beginning.*

</div>
