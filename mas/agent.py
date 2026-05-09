"""
MAS Agent — wraps DeepSeek chat API with a role and memory.

Each agent has:
  - name:        human-readable identifier
  - role:        what this agent does (becomes its system prompt)
  - model:       which DeepSeek model to use
  - temperature: creativity knob (0.0 = deterministic)
  - history:     sliding window of past messages for context
"""

from openai import OpenAI


class Agent:
    def __init__(self, name, role, model="deepseek-chat", temperature=0.7,
                 history_size=10):
        self.name = name
        self.role = role
        self.model = model
        self.temperature = temperature
        self.history_size = history_size
        self.history = []  # list of {"role": ..., "content": ...}

    def _client(self):
        """Build an OpenAI-compatible client pointed at DeepSeek."""
        from os import environ
        return OpenAI(
            api_key=environ.get("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com",
        )

    def _build_messages(self, user_message):
        """Assemble the message list: system prompt + recent history + new msg."""
        messages = [{"role": "system", "content": self.role}]
        recent = self.history[-(self.history_size * 2):]  # both sides
        messages.extend(recent)
        messages.append({"role": "user", "content": user_message})
        return messages

    def ask(self, message):
        """Send a message to this agent and return its reply text."""
        client = self._client()
        messages = self._build_messages(message)

        resp = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=self.temperature,
        )

        reply = resp.choices[0].message.content

        # store turn in sliding history
        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": reply})

        return reply

    def reset(self):
        """Clear conversation history so the agent starts fresh."""
        self.history = []
