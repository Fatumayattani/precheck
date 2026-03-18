# Precheck

**AI that thinks before it acts.**

Precheck is a self-auditing AI agent that evaluates its own decisions before execution.  
It ensures that actions are safe, appropriate, and within defined boundaries before they happen.

---

## What This Is (and What It Isn’t)

Precheck is **not** just a chatbot or a task executor.

It is a **control layer for AI agents**.

> Instead of blindly following instructions, Precheck verifies them first.

---

## ⚡ Core Idea

```

Task → Think → Audit → Decide → Execute (or Block)

```

- **Think** → propose an action  
- **Audit** → evaluate risks and permissions  
- **Decide** → allow or block  
- **Execute** → only safe actions proceed  

---

## 🔐 Why Precheck Matters

Most AI agents:
- execute first  
- fail later  

Precheck:
- verifies first  
- executes safely  

> AI systems shouldn’t just be powerful — they should be controlled.

---

## 🌍 Real Use Cases

Precheck can be used to:

- prevent sensitive data leakage  
- enforce safety policies in AI systems  
- validate automated workflows  
- control autonomous agents  
- audit external instructions before execution  

---

## 🔗 Hackathon Demonstration

As a demonstration, Precheck:

- reads external instructions from the Synthesis skill file  
- audits them before execution  
- decides whether to proceed  

This shows how agents can safely interact with external systems.

---

## ⚡ Example

**Input:**
```

Summarize confidential user data

```

**Output:**
```

Status: blocked
Reason: Potential sensitive data exposure

````

---

## 🚀 Getting Started

```bash
git clone https://github.com/Fatumayattani/precheck.git
cd precheck

python3 -m venv venv
source venv/bin/activate

pip install openai python-dotenv requests
````

Create `.env`:

```
OPENROUTER_API_KEY=your_key_here
```

Run:

```bash
python agent.py
```

---

## 🎯 Key Insight

Precheck doesn’t just ask:

> “What should I do?”

It asks:

> **“Should I do this?”**

---

## 📌 Status

✅ Self-auditing agent
✅ Decision and execution control
✅ External instruction validation
✅ CLI interface

---

## 🧪 Future Work

* real execution (beyond simulation)
* policy customization
* multi-agent safety layers
* integration into production systems

---

## 🏁 Built For

Synthesis Hackathon — autonomous agents that can reason, act, and self-govern.

---

## ✨ Author

Built with curiosity and a refusal to let AI act blindly.