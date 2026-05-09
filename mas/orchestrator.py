"""
Orchestrator — routes messages between agents.

Patterns demonstrated:
  - broadcast:   one message → all agents (parallel gathering)
  - pipeline:    agent A → agent B → agent C (sequential hand-off)
  - debate:      agents criticise each other's answers in rounds
  - delegate:    a manager agent picks which specialist to call
"""

from concurrent.futures import ThreadPoolExecutor


class Orchestrator:
    """Holds a named collection of agents and provides messaging patterns."""

    def __init__(self):
        self.agents = {}  # name → Agent instance
        self.log = []     # human-readable transcript

    def add(self, agent):
        self.agents[agent.name] = agent

    # ------------------------------------------------------------------
    # messaging patterns
    # ------------------------------------------------------------------

    def broadcast(self, message):
        """Send the same message to every agent in parallel.  Returns
        a dict of {agent_name: reply}."""
        results = {}

        with ThreadPoolExecutor() as pool:
            futures = {
                pool.submit(agent.ask, message): name
                for name, agent in self.agents.items()
            }
            for fut in futures:
                name = futures[fut]
                reply = fut.result()
                results[name] = reply
                self._trace(name, message, reply)

        return results

    def pipeline(self, agents, seed_message):
        """Pass the output of each agent as input to the next.  The last
        agent's reply is returned as the final string."""
        payload = seed_message
        for agent in agents:
            reply = agent.ask(payload)
            payload = reply
            self._trace(agent.name, f"← previous output", reply)
        return payload

    def debate(self, agents, topic, rounds=2):
        """Agents take turns attacking / improving each other's answer.

        Round 1: each agent gives an initial answer.
        Round N: each agent sees the *last agent's* answer and critiques it.

        Returns the final answer from the last agent in the last round."""
        last = topic
        for r in range(rounds):
            for agent in agents:
                prompt = (f"Topic: {topic}\n\nPrevious response to critique "
                          f"and improve upon:\n{last}")
                last = agent.ask(prompt)
                self._trace(agent.name, f"round-{r+1}", last)
        return last

    def delegate(self, manager, message, specialists):
        """The *manager* agent decides which specialist to call, then
        dispatches the message to that specialist.  Returns both the
        choice and the answer.

        manager must reply with exactly the name of the chosen agent as
        its first word, e.g. \"Researcher I think we need research first.\"
        """
        # 1 – ask the manager who to call
        specialist_list = "\n".join(f"- {s.name}: {s.role}"
                                     for s in specialists)
        decision_prompt = (
            f"Available specialists:\n{specialist_list}\n\n"
            f"Task: {message}\n\n"
            f"Reply with ONLY the name of the best specialist for this task."
        )
        choice = manager.ask(decision_prompt).strip()

        # 2 – find and call that specialist
        picked = None
        for s in specialists:
            if s.name.lower() in choice.lower():
                picked = s
                break
        if picked is None:
            picked = specialists[0]  # fallback

        self._trace(manager.name, f"delegates to {picked.name}", "")
        answer = picked.ask(message)
        self._trace(picked.name, message, answer)
        return picked.name, answer

    # ------------------------------------------------------------------
    # helpers
    # ------------------------------------------------------------------

    def _trace(self, name, user_msg, reply):
        entry = f"[{name}]\n  ← {user_msg[:120]}\n  → {reply[:120]}"
        self.log.append(entry)
        print(entry)
        print("-" * 50)

    def reset_all(self):
        for a in self.agents.values():
            a.reset()
        self.log = []
