
import chess
import chess.pgn
import random
import time

from pathlib import Path
from datetime import datetime
from core import Chimera


VERSION = "0.4.0"

MODES = {
    "1": ("FAST", 6.0),
    "2": ("NORMAL", 15.0),
    "3": ("COMPETITIVE", 30.0),
    "4": ("BOSS RUSH", 60.0)
}


def select(prompt, options):

    while True:

        value = input(prompt).strip()

        if value in options:
            return value

        print("[ERROR] Invalid selection.")


def show_banner():

    print("=" * 60)
    print("              C H I M E R A")
    print(f"          V{VERSION} - THE COUNCIL")
    print("          SyntaxError Interactive")
    print("=" * 60)


def save_match(board, chimera_color, opponent, mode):

    game = chess.pgn.Game.from_board(board)

    game.headers["Event"] = "CHIMERA Arena"
    game.headers["Site"] = "Local"
    game.headers["Date"] = datetime.now().strftime(
        "%Y.%m.%d"
    )

    game.headers["White"] = (
        "CHIMERA"
        if chimera_color == chess.WHITE
        else opponent
    )

    game.headers["Black"] = (
        "CHIMERA"
        if chimera_color == chess.BLACK
        else opponent
    )

    game.headers["Result"] = board.result(
        claim_draw=True
    )

    game.headers["ChimeraVersion"] = VERSION
    game.headers["ChimeraMode"] = mode

    folder = Path(__file__).resolve().parent / "matches"

    folder.mkdir(
        parents=True,
        exist_ok=True
    )

    filename = datetime.now().strftime(
        "match_%Y%m%d_%H%M%S_%f.pgn"
    )

    path = folder / filename

    path.write_text(
        str(game) + "\n",
        encoding="utf-8"
    )

    print(f"\n[SAVED] {path}")


def show_board(board):

    print("\n" + "=" * 45)

    print(
        board.unicode(
            borders=True,
            empty_square="·"
        )
    )

    print(f"\nTurn: {'White' if board.turn else 'Black'}")
    print(f"Move number: {board.fullmove_number}")
    print(f"FEN: {board.fen()}")

    if board.is_check():
        print("[WARNING] CHECK!")

    print("=" * 45)


def main():

    show_banner()

    chimera = None
    board = chess.Board()

    chimera_color = None
    opponent = "Opponent"

    mode_name = "NORMAL"
    think_time = 15.0

    start = None
    thinking_times = []

    try:

        chimera = Chimera()

        if not chimera.engines:

            print("[ERROR] No engines connected.")
            return

        # ==============================
        # SIDE SELECTION
        # ==============================

        print("\n=== SELECT SIDE ===")
        print("1. CHIMERA plays White")
        print("2. CHIMERA plays Black")
        print("3. Random side")

        side = select(
            "Select: ",
            ("1", "2", "3")
        )

        if side == "1":
            chimera_color = chess.WHITE

        elif side == "2":
            chimera_color = chess.BLACK

        else:
            chimera_color = random.choice(
                [chess.WHITE, chess.BLACK]
            )

        # ==============================
        # THINKING MODE
        # ==============================

        print("\n=== SELECT THINKING MODE ===")

        for key, (name, seconds) in MODES.items():

            print(
                f"{key}. {name} - {seconds:.0f}s"
            )

        mode = select(
            "Select: ",
            MODES
        )

        mode_name, think_time = MODES[mode]

        opponent = input(
            "\nOpponent name: "
        ).strip() or "Opponent"

        print("\n=== MATCH CONFIGURATION ===")

        print(f"Opponent: {opponent}")

        print(
            "CHIMERA side: "
            + (
                "White"
                if chimera_color
                else "Black"
            )
        )

        print(f"Mode: {mode_name}")
        print(f"Thinking budget: {think_time}s")
        print(f"Engines: {len(chimera.engines)}")

        print("\nCommands:")
        print("quit  - End match")
        print("fen   - Show FEN")
        print("stats - Show engine statistics")
        print("legal - Show legal moves")

        start = time.perf_counter()

        # ==============================
        # MATCH LOOP
        # ==============================

        while not board.is_game_over(
            claim_draw=True
        ):

            show_board(board)

            if board.turn == chimera_color:

                print("\n[CHIMERA] Thinking...")

                turn_start = time.perf_counter()

                move = chimera.think(
                    board,
                    total_time=think_time
                )

                elapsed = (
                    time.perf_counter()
                    - turn_start
                )

                if move is None:
                    print("[ERROR] No move returned.")
                    break

                if move not in board.legal_moves:
                    print("[ERROR] Illegal engine move.")
                    break

                thinking_times.append(elapsed)

                print("\n=== CHIMERA MOVE ===")
                print(f"SAN: {board.san(move)}")
                print(f"UCI: {move.uci()}")
                print(f"Thinking time: {elapsed:.2f}s")

                board.push(move)

            else:

                user = input(
                    f"\n{opponent} move: "
                ).strip()

                command = user.lower()

                if command == "quit":
                    break

                if command == "fen":

                    print(board.fen())
                    continue

                if command == "stats":

                    chimera.report()
                    continue

                if command == "legal":

                    print(
                        ", ".join(
                            board.san(move)
                            for move in board.legal_moves
                        )
                    )

                    continue

                try:

                    move = board.parse_san(user)

                except ValueError:

                    try:

                        move = board.parse_uci(
                            user.lower()
                        )

                    except ValueError:

                        print("[ERROR] Invalid move.")
                        continue

                if move not in board.legal_moves:

                    print("[ERROR] Illegal move.")
                    continue

                board.push(move)

    except KeyboardInterrupt:

        print("\n[INTERRUPTED] Match stopped.")

    except Exception as error:

        print(f"\n[FATAL ERROR] {error}")

    finally:

        try:

            if start is not None:

                print("\n=== MATCH REPORT ===")

                show_board(board)

                result = board.result(
                    claim_draw=True
                )

                print(f"Result: {result}")

                outcome = board.outcome(
                    claim_draw=True
                )

                if outcome is not None:

                    print(
                        "Termination: "
                        + outcome.termination.name
                    )

                else:

                    print("Termination: Incomplete")

                print(f"Mode: {mode_name}")
                print(f"Plies: {len(board.move_stack)}")

                elapsed = time.perf_counter() - start

                print(
                    f"Match duration: {elapsed:.2f}s"
                )

                if thinking_times:

                    average = (
                        sum(thinking_times)
                        / len(thinking_times)
                    )

                    print(
                        f"Average thinking time: "
                        f"{average:.2f}s"
                    )

                save_match(
                    board,
                    chimera_color,
                    opponent,
                    mode_name
                )

        finally:

            if chimera is not None:
                chimera.close()


if __name__ == "__main__":
    main()
