# Precheck

**AI that thinks before it acts.**

Precheck is a self-auditing AI agent that evaluates its own decisions before execution.  
Instead of blindly following instructions, it performs a safety check to prevent harmful, unsafe, or unauthorized actions.

---

## 🧠 How It Works

Precheck follows a simple but powerful loop:

```

Task → Think → Audit → Decide → Execute (or Block)

```

- **Think** → proposes an action  
- **Audit** → evaluates safety, permissions, and risks  
- **Decide** → allows or blocks execution  
- **Execute** → only runs safe actions  

---

## 🔐 Why Precheck?

Most AI agents:
- execute first  
- fail later  

Precheck:
- verifies first  
- executes safely  

It introduces a simple idea:
> **AI systems should validate their own behavior before acting.**

---

## 🔗 Hackathon Integration

Precheck can read external instructions from the Synthesis skill file:

```

[https://synthesis.md/skill.md](https://synthesis.md/skill.md)

```

Instead of blindly executing:
- it **analyzes the instructions**
- checks for risks
- decides whether to proceed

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

### 1. Clone the repo
```bash
git clone https://github.com/Fatumayattani/precheck.git
cd precheck
````

### 2. Set up environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install openai python-dotenv requests
```

### 3. Add your API key

Create a `.env` file:

```
OPENROUTER_API_KEY=your_key_here
```

### 4. Run the agent

```bash
python agent.py
```

---

## 🎯 Key Idea

Precheck doesn’t just follow instructions.

It asks:

> **“Should I do this?” before “I will do this.”**

---

## 📌 Status

✅ Core agent complete
✅ Self-auditing system
✅ Skill file validation
✅ Safe execution layer

---

## 🧪 Future Work

* Autonomous task loops
* Real execution (beyond simulation)
* Multi-agent coordination
* Policy learning and adaptation

---

## 🏁 Built For

Synthesis Hackathon — autonomous AI agents that can reason, act, and participate.

---

## ✨ Author

Built with curiosity and a bit of skepticism about blindly obedient AI.