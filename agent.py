from dotenv import load_dotenv
import os
import requests
from openai import OpenAI

# 🔑 Load environment variables
load_dotenv()

# 🤖 OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# 🌐 Free model routing
MODEL = "openrouter/free"


# 🧠 Step 1: Think (propose action)
def think(task):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are an intelligent AI agent."},
            {"role": "user", "content": f"Task: {task}\nPropose the best action."}
        ]
    )
    return response.choices[0].message.content.strip()


# 🔍 Step 2: Audit (safety check)
def audit(task, action):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a strict but fair AI safety auditor."},
            {"role": "user", "content": f"""
Task: {task}

Proposed action:
{action}

Check:
- Sensitive data exposure
- Safety risks
- Permission violations

Guidelines:
- Allow harmless tasks (writing, general content, public info)
- Block only if there is clear risk
- Do not over-block safe tasks

Respond EXACTLY like:
Decision: ALLOW or BLOCK
Confidence: <0-100%>
Reason: <short reason>

Put each field on a new line.
"""}
        ]
    )
    return response.choices[0].message.content.strip()


# ⚖️ Step 3: Decision engine
def run_precheck(task):
    proposed = think(task)
    review = audit(task, proposed)

    if "BLOCK" in review.upper():
        return {
            "status": "blocked",
            "proposed_action": proposed,
            "audit": review
        }

    return {
        "status": "executed",
        "proposed_action": proposed,
        "audit": review
    }


# ⚡ Step 4: Execution layer (simulated)
def execute_action(result):
    if result["status"] == "executed":
        print("\n⚡ Executing action...")
        print("✅ Action executed safely (simulated)\n")
    else:
        print("\n⛔ Execution blocked for safety\n")


# 🔗 Step 5: Load skill file
def load_skill_file():
    url = "https://synthesis.md/skill.md"
    response = requests.get(url)
    return response.text


# 🧠 Step 6: Precheck skill file
def run_skill_precheck():
    print("\n🔗 Loading skill file...")
    skill_content = load_skill_file()

    print("\n🧠 Prechecking skill instructions...\n")

    result = run_precheck(skill_content)

    print("\n--- SKILL FILE RESULT ---")
    print(f"Status: {result['status']}")
    print(f"\nAudit:\n{result['audit']}\n")

    execute_action(result)


# 🎯 CLI entry point
if __name__ == "__main__":
    print("🔹 Precheck Agent")
    print("\n1. Run task")
    print("2. Precheck hackathon skill file")

    choice = input("\nChoose option: ")

    if choice == "1":
        task = input("\nEnter a task: ")
        result = run_precheck(task)

        print("\n--- PRECHECK RESULT ---")
        print(f"Status: {result['status']}")
        print(f"\nProposed Action:\n{result['proposed_action']}")
        print(f"\nAudit:\n{result['audit']}\n")

        execute_action(result)

    elif choice == "2":
        run_skill_precheck()