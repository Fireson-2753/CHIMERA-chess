
import chess
import chess.engine
import math
import time

from pathlib import Path
from collections import defaultdict

import sys

BASE = (
    Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False)
    else Path(__file__).resolve().parent
)
ENGINE_DIR = BASE / "engines"

VERSION = "0.4.0"

THINK_TIME = 30.0
MAX_CANDIDATES = 3

CONFIG = [
    # Name, folder, weight, hash MB, enabled

    ("Stockfish", "stockfish", 0.25, 128, True),
    ("Lc0", "lc0", 0.20, 32, True),
    ("Ethereal", "ethereal", 0.10, 32, True),
    ("Koivisto", "koivisto", 0.10, 32, True),
    ("RubiChess", "rubichess", 0.10, 32, True),
    ("PlentyChess", "plentychess", 0.10, 32, True),
    ("Arasan", "arasan", 0.05, 32, True),

    # Pending security review
    ("Berserk", "berserk", 0.10, 32, False),
]


class Chimera:

    VERSION = VERSION

    def __init__(self):

        self.engines = {}
        self.turns = 0

        self.stats = defaultdict(
            lambda: {
                "proposals": 0,
                "selected": 0,
                "errors": 0
            }
        )

        print("=" * 58)
        print(f"CHIMERA CORE V{self.VERSION}")
        print("THE COUNCIL")
        print("SyntaxError Interactive")
        print("=" * 58)

        self.boot()

    # ==========================================
    # ENGINE DISCOVERY
    # ==========================================

    def find_engine(self, folder):

        directory = ENGINE_DIR / folder

        if not directory.exists():
            return None

        exact = directory / f"{folder}.exe"

        if exact.is_file():
            return exact

        candidates = [
            path
            for path in directory.rglob("*.exe")
            if path.stem.lower().startswith(folder.lower())
        ]

        if len(candidates) == 1:
            return candidates[0]

        if len(candidates) > 1:

            print(
                f"[AMBIGUOUS] {folder}: "
                "Multiple executables found."
            )

            print(
                f"Select and rename the correct "
                f"executable to {folder}.exe"
            )

        return None

    # ==========================================
    # BOOT
    # ==========================================

    def boot(self):

        for name, folder, weight, hash_mb, enabled in CONFIG:

            if not enabled:
                print(f"[DISABLED] {name}")
                continue

            path = self.find_engine(folder)

            if path is None:
                print(f"[MISSING] {name}")
                continue

            engine = None

            try:

                engine = chess.engine.SimpleEngine.popen_uci(
                    str(path),
                    cwd=str(path.parent),
                    timeout=15
                )

                options = {}

                if "Threads" in engine.options:
                    options["Threads"] = 1

                if "Hash" in engine.options:

                    option = engine.options["Hash"]
                    value = hash_mb

                    if option.min is not None:
                        value = max(value, option.min)

                    if option.max is not None:
                        value = min(value, option.max)

                    options["Hash"] = value

                if "Ponder" in engine.options:
                    # Ponder is managed by python-chess.
                    pass

                if options:
                    engine.configure(options)

                engine.ping()

                self.engines[name] = {
                    "engine": engine,
                    "weight": weight,
                    "path": path,
                    "hash": options.get("Hash", 0)
                }

                print(
                    f"[ONLINE] {name}"
                    f" | Weight: {weight:.0%}"
                )

            except Exception as error:

                if engine is not None:
                    engine.close()

                print(f"[FAILED] {name}: {error}")

        print("-" * 58)

        print(
            f"COUNCIL ONLINE: "
            f"{len(self.engines)}/{len(CONFIG)}"
        )

        hash_total = sum(
            data["hash"]
            for data in self.engines.values()
        )

        print(f"Configured Hash: {hash_total} MB")
        print("-" * 58)

        if not self.engines:
            raise RuntimeError("No engines available.")

    # ==========================================
    # SCORE NORMALIZATION
    # ==========================================

    def normalize(self, score, color):

        score = score.pov(color)

        if score.is_mate():

            mate = score.mate()

            if mate is None:
                return 0.0

            distance = min(abs(mate), 100)

            value = 1.0 - distance * 0.001

            if mate > 0:
                return value

            return -value

        cp = score.score()

        if cp is None:
            return 0.0

        return 0.89 * math.tanh(cp / 400.0)

    # ==========================================
    # SAFE ANALYSIS
    # ==========================================

    def analyse(self, name, board, seconds, move=None):

        data = self.engines[name]

        kwargs = {}

        if move is not None:
            kwargs["root_moves"] = [move]

        try:

            return data["engine"].analyse(
                board,
                chess.engine.Limit(
                    time=max(0.05, seconds)
                ),
                **kwargs
            )

        except Exception as error:

            self.stats[name]["errors"] += 1

            print(f"[ERROR] {name}: {error}")

            return None

    # ==========================================
    # COLLECTIVE INTELLIGENCE
    # ==========================================

    def think(self, board, total_time=None):

        if board.is_game_over():
            return None

        if total_time is None:
            total_time = THINK_TIME

        total_time = max(1.0, float(total_time))

        start = time.perf_counter()

        self.turns += 1

        color = board.turn

        legal = list(board.legal_moves)

        if len(legal) == 1:
            return legal[0]

        proposals = {}
        support = defaultdict(float)

        print("\n" + "=" * 58)
        print(f"CHIMERA DELIBERATION #{self.turns}")
        print("=" * 58)

        # ======================================
        # PHASE 1: PROPOSALS
        # ======================================

        print("\n=== PHASE 1: PROPOSALS ===")

        proposal_time = (
            total_time * 0.40 / len(self.engines)
        )

        for name, data in self.engines.items():

            result = self.analyse(
                name,
                board,
                proposal_time
            )

            if not result:
                continue

            pv = result.get("pv", [])

            if not pv:
                continue

            move = pv[0]

            if move not in board.legal_moves:
                continue

            proposals[name] = move

            support[move] += data["weight"]

            self.stats[name]["proposals"] += 1

            score = result.get("score")

            evaluation = (
                score.pov(color)
                if score is not None
                else "N/A"
            )

            print(f"\n[{name}]")
            print(f"Move: {board.san(move)}")
            print(f"Evaluation: {evaluation}")
            print(f"Depth: {result.get('depth', '?')}")
            print(f"Weight: {data['weight']:.0%}")

        if not proposals:
            raise RuntimeError(
                "All engines failed to propose a move."
            )

        candidates = sorted(
            support,
            key=lambda move: (
                -support[move],
                move.uci()
            )
        )[:MAX_CANDIDATES]

        print("\n=== SHORTLIST ===")

        for move in candidates:

            print(
                f"{board.san(move)}"
                f" | Support: {support[move]:.0%}"
            )

        # ======================================
        # CONSENSUS
        # ======================================

        if len(candidates) == 1:

            print("\n[CONSENSUS]")

            return self.finalize(
                board,
                candidates[0],
                proposals,
                start
            )

        # ======================================
        # PHASE 2: CROSS EVALUATION
        # ======================================

        print("\n=== PHASE 2: CROSS EVALUATION ===")

        remaining = max(
            0.1,
            total_time - (
                time.perf_counter() - start
            )
        )

        evaluation_time = (
            remaining /
            (len(self.engines) * len(candidates))
        )

        results = {}

        for name, data in self.engines.items():

            scores = {}

            print(f"\n[{name}]")

            for move in candidates:

                result = self.analyse(
                    name,
                    board,
                    evaluation_time,
                    move
                )

                if not result:
                    continue

                score = result.get("score")

                if score is None:
                    continue

                value = self.normalize(score, color)

                scores[move] = value

                print(
                    f"{board.san(move):8}"
                    f" | {value:+.5f}"
                )

            if len(scores) == len(candidates):
                results[name] = scores

            else:
                print("[INCOMPLETE EVALUATION]")

        # ======================================
        # PHASE 3: SYNTHESIS
        # ======================================

        print("\n=== PHASE 3: SYNTHESIS ===")

        if not results:

            print("[WARNING] Using proposal support.")

            return self.finalize(
                board,
                candidates[0],
                proposals,
                start
            )

        ranking = {}

        total_weight = sum(
            self.engines[name]["weight"]
            for name in results
        )

        for move in candidates:

            weighted_score = sum(
                scores[move] *
                self.engines[name]["weight"]

                for name, scores in results.items()
            )

            ranking[move] = (
                weighted_score / total_weight
            )

        ranked = sorted(
            ranking.items(),
            key=lambda item: (
                -item[1],
                -support[item[0]],
                item[0].uci()
            )
        )

        for index, (move, score) in enumerate(
            ranked,
            start=1
        ):

            print(
                f"#{index} {board.san(move):8}"
                f" | Collective: {score:+.6f}"
            )

        return self.finalize(
            board,
            ranked[0][0],
            proposals,
            start
        )

    # ==========================================
    # FINAL DECISION
    # ==========================================

    def finalize(self, board, move, proposals, start):

        elapsed = time.perf_counter() - start

        supporters = []

        for name, proposal in proposals.items():

            if proposal == move:

                self.stats[name]["selected"] += 1

                supporters.append(name)

        print("\n=== FINAL DECISION ===")
        print(f"[CHIMERA] {board.san(move)}")
        print(f"UCI: {move.uci()}")
        print(f"Time: {elapsed:.2f}s")
        print(
            "Original supporters: "
            + ", ".join(supporters)
        )

        return move

    # ==========================================
    # STATISTICS
    # ==========================================

    def report(self):

        print("\n=== COUNCIL PERFORMANCE ===")

        for name in self.engines:

            data = self.stats[name]

            proposals = data["proposals"]
            selected = data["selected"]
            errors = data["errors"]

            agreement = (
                selected / proposals * 100
                if proposals
                else 0.0
            )

            print(f"\n[{name}]")
            print(f"Proposals: {proposals}")
            print(f"Selected: {selected}")
            print(f"Agreement: {agreement:.1f}%")
            print(f"Errors: {errors}")

    # ==========================================
    # SHUTDOWN
    # ==========================================

    def close(self):

        self.report()

        print("\n=== COUNCIL SHUTDOWN ===")

        for name, data in self.engines.items():

            try:
                data["engine"].quit()

            except Exception:
                data["engine"].close()

            print(f"[OFFLINE] {name}")

        self.engines.clear()

        print("CHIMERA OFFLINE.")
