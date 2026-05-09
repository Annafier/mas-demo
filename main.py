"""
Run these examples with:

    pip install -r requirements.txt
    cp .env.example .env         # then edit .env with your real API key
    python main.py
"""

import os
from dotenv import load_dotenv
from mas.agent import Agent
from mas.orchestrator import Orchestrator

load_dotenv()  # reads .env → os.environ

# ---------------------------------------------------------------------------
# example 1 — broadcast (parallel fact-checking)
# ---------------------------------------------------------------------------

def demo_broadcast():
    print("\n" + "=" * 60)
    print("PATTERN: Broadcast — parallel agents check the same question")
    print("=" * 60)

    orch = Orchestrator()

    # Three agents with different "lenses"
    orch.add(Agent(
        name="Optimist",
        role="You are a relentlessly optimistic analyst. Emphasise upside.",
        temperature=0.8,
    ))
    orch.add(Agent(
        name="Pessimist",
        role="You are a cautious, risk-focused analyst. Always point out "
              "downsides and worst-case scenarios.",
        temperature=0.8,
    ))
    orch.add(Agent(
        name="Pragmatist",
        role="You are a pragmatic, balanced analyst. Weigh pros and cons "
              "evenly and suggest a concrete next step.",
        temperature=0.5,
    ))

    answers = orch.broadcast("Will AI agents replace software engineers by 2030?")
    print("\n► Optimist  says:", answers.get("Optimist", "…")[:200])
    print("► Pessimist says:", answers.get("Pessimist", "…")[:200])
    print("► Pragmatist says:", answers.get("Pragmatist", "…")[:200])


# ---------------------------------------------------------------------------
# example 2 — pipeline (sequential refinement)
# ---------------------------------------------------------------------------

def demo_pipeline():
    print("\n" + "=" * 60)
    print("PATTERN: Pipeline — draft → review → polish")
    print("=" * 60)

    orch = Orchestrator()

    drafter = Agent(
        name="Drafter",
        role="You write first drafts. Be concise but complete.",
        temperature=0.7,
    )
    reviewer = Agent(
        name="Reviewer",
        role="You are a strict editor. Point out flaws, suggest improvements, "
              "and rewrite the text to be clearer and more accurate.",
        temperature=0.4,
    )
    polisher = Agent(
        name="Polisher",
        role="You are a professional copy editor. Make the text engaging, "
              "grammatically perfect, and publication-ready. Do NOT add new "
              "facts — only improve language.",
        temperature=0.5,
    )

    orch.add(drafter)
    orch.add(reviewer)
    orch.add(polisher)

    final = orch.pipeline(
        [drafter, reviewer, polisher],
        "Explain what a multi-agent system is in two paragraphs.",
    )
    print("\n► FINAL (after 3-agent pipeline):")
    print(final)


# ---------------------------------------------------------------------------
# example 3 — debate (adversarial refinement)
# ---------------------------------------------------------------------------

def demo_debate():
    print("\n" + "=" * 60)
    print("PATTERN: Debate — agents critique each other")
    print("=" * 60)

    orch = Orchestrator()

    pro = Agent(
        name="Pro",
        role="You argue IN FAVOUR of the topic. Be persuasive.",
        temperature=0.9,
    )
    con = Agent(
        name="Con",
        role="You argue AGAINST the topic. Be persuasive.",
        temperature=0.9,
    )

    orch.add(pro)
    orch.add(con)

    final = orch.debate(
        [pro, con],
        topic="Python should remove the GIL entirely.",
        rounds=2,
    )
    print("\n► DEBATE FINAL ANSWER:")
    print(final)


# ---------------------------------------------------------------------------
# example 4 — delegation (manager picks a specialist)
# ---------------------------------------------------------------------------

def demo_delegate():
    print("\n" + "=" * 60)
    print("PATTERN: Delegate — manager routes to the right specialist")
    print("=" * 60)

    orch = Orchestrator()

    manager = Agent(
        name="Manager",
        role="You are a technical lead. Given a task and a list of "
              "specialists, pick the ONE best-suited agent. Reply with "
              "only their name.",
        temperature=0.2,
    )

    coder = Agent(
        name="Coder",
        role="You write Python code. Return working, commented code.",
        temperature=0.3,
    )
    writer = Agent(
        name="Writer",
        role="You write documentation, blog posts, and explanations.",
        temperature=0.7,
    )
    debugger = Agent(
        name="Debugger",
        role="You find and fix bugs in code. Explain the root cause.",
        temperature=0.3,
    )

    orch.add(manager)
    orch.add(coder)
    orch.add(writer)
    orch.add(debugger)

    who, answer = orch.delegate(
        manager,
        "My Flask app throws 'KeyError: DATABASE_URL' on startup. What's wrong?",
        [coder, writer, debugger],
    )
    print(f"\n► Manager chose: {who}")
    print(f"► Answer: {answer[:300]}")


# ---------------------------------------------------------------------------
# runner
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    if not os.environ.get("DEEPSEEK_API_KEY"):
        print("Set DEEPSEEK_API_KEY in .env (copy .env.example first)")
        exit(1)

    # uncomment the ones you want to try:
    demo_broadcast()
    # demo_pipeline()
    # demo_debate()
    # demo_delegate()
