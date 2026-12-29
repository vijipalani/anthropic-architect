"""Practice quiz in the terminal.
  ../.venv/Scripts/python.exe quiz.py --domain 1     drill one domain
  ../.venv/Scripts/python.exe quiz.py --drill        all 30 drill questions
  ../.venv/Scripts/python.exe quiz.py --mock         60 questions, 120 minutes, answers at the end
Enter A, B, C or D. Enter Q to stop early. Results are added to results.csv."""
import argparse, csv, datetime, json, pathlib, random, time

HERE = pathlib.Path(__file__).parent
DOMAINS = {1: "Agentic architecture", 2: "Tools and MCP", 3: "Claude Code",
           4: "Prompts and output", 5: "Context and reliability"}


def ask(q, n, total, header=""):
    print(f"\n{'-' * 70}\n{header}{n}/{total}  [{q['scenario']}]\n\n{q['question']}\n")
    texts = list(q["options"].values())
    random.shuffle(texts)
    options = dict(zip("ABCD", texts))
    for k, v in options.items():
        print(f"  {k}. {v}")
    correct = next(k for k, v in options.items() if v == q["options"][q["answer"]])
    while True:
        a = input("\nAnswer: ").strip().upper()
        if a in ("A", "B", "C", "D", "Q"):
            return a, correct, options
        print("Please enter A, B, C, D or Q.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--domain", type=int, choices=range(1, 6))
    g.add_argument("--drill", action="store_true")
    g.add_argument("--mock", action="store_true")
    a = p.parse_args()
    bank = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
    qs = [q for q in bank if q["set"] == ("mock" if a.mock else "drill") and a.domain in (None, q["domain"])]
    if not a.mock:
        random.shuffle(qs)
    start, done, missed = time.time(), [], []
    try:
        for n, q in enumerate(qs, 1):
            left = 120 - (time.time() - start) / 60
            if a.mock and left <= 0:
                print("\nTime is up.")
                break
            got, correct, options = ask(q, n, len(qs), f"{left:.0f} min left  " if a.mock else "")
            if got == "Q":
                break
            if a.mock and time.time() - start > 7200:
                print("\nTime ran out before that answer, so it is not counted.")
                break
            ok = got == correct
            done.append((q, ok))
            if not ok:
                missed.append((q, options[got]))
            if not a.mock:
                print(("Correct. " if ok else f"Not quite: {correct}. ") + f"(task {q['task']}) {q['why']}")
    except (KeyboardInterrupt, EOFError):
        print("\nStopped.")
    if not done:
        return
    if a.mock and missed:
        print(f"\n{'=' * 70}\nQuestions to review")
        for q, got in missed:
            print(f"\n{q['id']} (task {q['task']}) {q['question']}\n  You chose: {got}\n  Correct:   {q['options'][q['answer']]}\n  Why: {q['why']}")
    right = sum(ok for _, ok in done)
    total = len(qs) if a.mock else len(done)
    print(f"\n{'=' * 70}\nScore: {right}/{total} ({right / total:.0%})   Time: {(time.time() - start) / 60:.0f} min")
    for d in sorted({q["domain"] for q, _ in done}):
        r = [ok for q, ok in done if q["domain"] == d]
        print(f"  Domain {d} {DOMAINS[d]:<25} {sum(r)} of {len(r)} answered")
    print("This is a raw percentage, not Anthropic's scaled score.")
    path = HERE / "results.csv"
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "mode", "right", "total", "missed_tasks"])
        w.writerow([datetime.date.today(), "mock" if a.mock else f"domain {a.domain}" if a.domain else "drill",
                    right, total, " ".join(sorted({q["task"] for q, _ in missed}))])


if __name__ == "__main__":
    main()
