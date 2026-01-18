# know_your_rights_option_based.py
# Multi-turn, stateful, option-based Know Your Rights chatbot

def main():
    print("===================================================")
    print("   Know Your Rights Chatbot (Option-Based)         ")
    print("===================================================")
    print(
        "\nDISCLAIMER: This chatbot provides general legal information "
        "for situations BEFORE detention. It does NOT replace a lawyer.\n"
    )

    state = {
        "scenario": None,
        "location": None,
        "warrant": None,
        "done": False
    }

    while not state["done"]:
        if state["scenario"] is None:
            state["scenario"] = choose_scenario()
            if state["scenario"] == "detained":
                detained_exit()
                support_options()
                return

        if state["scenario"] == "police":
            police_flow(state)
        elif state["scenario"] == "ice":
            ice_flow(state)

        # AFTER main guidance, offer support resources
        offer = ask_choice(
            "Would you like additional support resources?",
            ["Yes", "No"]
        )

        if offer == "Yes":
            support_options()

        state["done"] = True

    print("\nStay safe. This session has ended.")


# ---------------------- Menu Helpers ----------------------

def ask_choice(prompt, options):
    print(f"\n{prompt}")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")

    while True:
        choice = input("Choose an option number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Please enter a valid option number.")


# ---------------------- Scenario Selection ----------------------

def choose_scenario():
    choice = ask_choice(
        "What best describes your situation right now?",
        [
            "Police interaction (traffic stop, at home, street)",
            "ICE / immigration officers",
            "I have already been arrested or detained"
        ]
    )

    if choice.startswith("Police"):
        return "police"
    elif choice.startswith("ICE"):
        return "ice"
    else:
        return "detained"


# ---------------------- Police Flow ----------------------

def police_flow(state):
    if state["location"] is None:
        state["location"] = ask_choice(
            "Where is the police interaction happening?",
            [
                "At my home",
                "During a traffic stop",
                "On the street / public place"
            ]
        )

    print("\nKey Rights:")
    print("- You have the right to remain silent.")
    print("- You can refuse consent to searches.")
    print("- Stay calm and do not physically resist.\n")

    if state["location"] == "At my home":
        state["warrant"] = ask_choice(
            "Have they shown you a judge-signed warrant?",
            ["Yes", "No", "I’m not sure"]
        )

        if state["warrant"] != "Yes":
            print("\nWhat to do RIGHT NOW:")
            print("- Do NOT open the door.")
            print("- Speak through the door if you speak at all.")
            print("Say: 'Please show me a judge-signed warrant.'")
        else:
            print("\nIf they have a valid warrant:")
            print("- Do not resist.")
            print("- Remain silent and ask for a lawyer.")

    elif state["location"] == "During a traffic stop":
        print("\nSay:")
        print("- 'I do not consent to any searches.'")
        print("- 'Am I free to leave?'")

    else:
        print("\nSay:")
        print("- 'Am I being detained?'")
        print("- 'I choose to remain silent.'")

    reassurance()


# ---------------------- ICE Flow ----------------------

def ice_flow(state):
    state["location"] = ask_choice(
        "Where are the immigration officers?",
        [
            "At my door",
            "At my workplace",
            "Somewhere else"
        ]
    )

    print("\nKey Rights:")
    print("- You have the right to remain silent.")
    print("- Do NOT open the door without a judge-signed warrant.")
    print("Say: 'I choose to remain silent.'")

    reassurance()


# ---------------------- Support Options ----------------------

def support_options():
    choice = ask_choice(
        "Support resources:",
        [
            "Find a lawyer or legal aid organization",
            "Civil rights organizations",
            "What to do if your rights were violated",
            "Exit"
        ]
    )

    if choice.startswith("Find a lawyer"):
        print("\nLegal Support:")
        print("- Legal Services Corp: https://www.lsc.gov")
        print("- ACLU affiliates: https://www.aclu.org/affiliates")
        print("- Immigration help: https://www.immigrationadvocates.org")

    elif choice.startswith("Civil rights"):
        print("\nCivil Rights Organizations:")
        print("- ACLU: https://www.aclu.org")
        print("- National Lawyers Guild: https://www.nlg.org")
        print("- NAACP LDF: https://www.naacpldf.org")

    elif choice.startswith("What to do"):
        print("\nIf your rights were violated:")
        print("- Write down names, badge numbers, and details ASAP")
        print("- Seek legal counsel")
        print("- File a complaint")

    else:
        print("\nExiting support options.")


# ---------------------- Safety Exit ----------------------

def detained_exit():
    print("\n⚠️ You appear to already be detained.")
    print("This chatbot cannot provide step-by-step guidance.")
    print("Clearly request a lawyer immediately.")
    print("ACLU: https://www.aclu.org/know-your-rights")


# ---------------------- Reassurance ----------------------

def reassurance():
    print("\nReassurance:")
    print("Knowing and asserting your rights is legal and responsible.")


# ---------------------- Run ----------------------

if __name__ == "__main__":
    main()