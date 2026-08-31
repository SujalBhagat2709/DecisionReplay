"""
DecisionReplay Studio
---------------------
Interactive interface for DecisionReplay.

Features:
- Create decisions
- Record information available at decision time
- Record original reasoning
- Add expected outcomes
- Add actual outcomes
- Replay a decision
- Compare expected vs actual results
- Generate lessons
"""

from decision_replay import DecisionReplay


class DecisionReplayStudio:

    def __init__(self):

        self.system = DecisionReplay()

    # ----------------------------------
    # Create Decision
    # ----------------------------------
    def create_decision(self):

        print(
            "\n========== CREATE DECISION ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        if not decision_id:

            print(
                "\nDecision ID cannot be empty."
            )

            return

        if self.system.find_decision(
                decision_id):

            print(
                "\nDecision ID already exists."
            )

            return

        title = input(
            "Decision Title: "
        ).strip()

        if not title:

            print(
                "\nDecision title cannot be empty."
            )

            return

        decision_maker = input(
            "Decision Maker: "
        ).strip()

        if not decision_maker:

            print(
                "\nDecision maker cannot be empty."
            )

            return

        context = input(
            "Decision Context: "
        ).strip()

        if not context:

            print(
                "\nContext cannot be empty."
            )

            return

        chosen_option = input(
            "Chosen Option: "
        ).strip()

        if not chosen_option:

            print(
                "\nChosen option cannot be empty."
            )

            return

        decision_date = input(
            "Decision Date: "
        ).strip()

        if not decision_date:

            print(
                "\nDecision date cannot be empty."
            )

            return

        decision = self.system.create_decision(

            decision_id,
            title,
            decision_maker,
            context,
            chosen_option,
            decision_date

        )

        print(
            "\nDecision created successfully."
        )

        print(
            f"Decision: {decision['Title']}"
        )

    # ----------------------------------
    # Add Information
    # ----------------------------------
    def add_information(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== ADD DECISION-TIME INFORMATION ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        factor = input(
            "Information / Factor: "
        ).strip()

        if not factor:

            print(
                "\nInformation factor cannot be empty."
            )

            return

        value = input(
            "Value: "
        ).strip()

        if not value:

            print(
                "\nValue cannot be empty."
            )

            return

        valid_importance = [

            "high",
            "medium",
            "low"

        ]

        while True:

            importance = input(
                "Importance "
                "(High/Medium/Low): "
            ).strip().lower()

            if importance in valid_importance:

                break

            print(
                "Please enter High, Medium, or Low."
            )

        self.system.add_information(

            decision_id,
            factor,
            value,
            importance

        )

        print(
            "\nDecision-time information recorded."
        )

    # ----------------------------------
    # Add Reasoning
    # ----------------------------------
    def add_reasoning(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== ADD ORIGINAL REASONING ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        reason = input(
            "Reasoning: "
        ).strip()

        if not reason:

            print(
                "\nReasoning cannot be empty."
            )

            return

        self.system.add_reasoning(

            decision_id,
            reason

        )

        print(
            "\nOriginal reasoning recorded."
        )

    # ----------------------------------
    # Add Expected Outcome
    # ----------------------------------
    def add_expected_outcome(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== ADD EXPECTED OUTCOME ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        outcome = input(
            "Expected Outcome: "
        ).strip()

        if not outcome:

            print(
                "\nOutcome cannot be empty."
            )

            return

        target = input(
            "Expected Target / Result: "
        ).strip()

        if not target:

            print(
                "\nTarget cannot be empty."
            )

            return

        self.system.add_expected_outcome(

            decision_id,
            outcome,
            target

        )

        print(
            "\nExpected outcome recorded."
        )

    # ----------------------------------
    # Add Actual Outcome
    # ----------------------------------
    def add_actual_outcome(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== ADD ACTUAL OUTCOME ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        outcome = input(
            "Outcome Name: "
        ).strip()

        if not outcome:

            print(
                "\nOutcome name cannot be empty."
            )

            return

        result = input(
            "Actual Result: "
        ).strip()

        if not result:

            print(
                "\nActual result cannot be empty."
            )

            return

        self.system.add_actual_outcome(

            decision_id,
            outcome,
            result

        )

        print(
            "\nActual outcome recorded."
        )

    # ----------------------------------
    # Add Manual Lesson
    # ----------------------------------
    def add_lesson(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== ADD LESSON ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        lesson = input(
            "Lesson Learned: "
        ).strip()

        if not lesson:

            print(
                "\nLesson cannot be empty."
            )

            return

        self.system.add_lesson(

            decision_id,
            lesson

        )

        print(
            "\nLesson recorded."
        )

    # ----------------------------------
    # View Decisions
    # ----------------------------------
    def view_decisions(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== DECISIONS ==========\n"
        )

        for decision in self.system.decisions:

            print(
                f"{decision['ID']} | "
                f"{decision['Title']}"
            )

            print(
                f"  Decision Maker: "
                f"{decision['Decision Maker']}"
            )

            print(
                f"  Chosen Option: "
                f"{decision['Chosen Option']}"
            )

            print(
                f"  Date: "
                f"{decision['Decision Date']}"
            )

            print(
                f"  Information Items: "
                f"{len(decision['Information'])}"
            )

            print(
                f"  Expected Outcomes: "
                f"{len(decision['Expected Outcomes'])}"
            )

            print(
                f"  Actual Outcomes: "
                f"{len(decision['Actual Outcomes'])}"
            )

            print()

    # ----------------------------------
    # View Decision Details
    # ----------------------------------
    def view_details(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        decision_id = input(
            "\nDecision ID: "
        ).strip()

        decision = self.system.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        print(
            "\n========== DECISION DETAILS ==========\n"
        )

        print(
            f"Title: "
            f"{decision['Title']}"
        )

        print(
            f"Decision Maker: "
            f"{decision['Decision Maker']}"
        )

        print(
            f"Date: "
            f"{decision['Decision Date']}"
        )

        print(
            f"Chosen Option: "
            f"{decision['Chosen Option']}"
        )

        print(
            "\nContext:"
        )

        print(
            decision["Context"]
        )

        print(
            "\nInformation Available At Decision Time:"
        )

        if decision["Information"]:

            for item in decision[
                    "Information"]:

                print(
                    f"- {item['Factor']}: "
                    f"{item['Value']} "
                    f"[{item['Importance']}]"
                )

        else:

            print(
                "- None recorded."
            )

        print(
            "\nOriginal Reasoning:"
        )

        if decision["Reasoning"]:

            for reason in decision[
                    "Reasoning"]:

                print(
                    f"- {reason}"
                )

        else:

            print(
                "- None recorded."
            )

        print(
            "\nExpected Outcomes:"
        )

        if decision["Expected Outcomes"]:

            for item in decision[
                    "Expected Outcomes"]:

                print(
                    f"- {item['Outcome']}: "
                    f"{item['Target']}"
                )

        else:

            print(
                "- None recorded."
            )

        print(
            "\nActual Outcomes:"
        )

        if decision["Actual Outcomes"]:

            for item in decision[
                    "Actual Outcomes"]:

                print(
                    f"- {item['Outcome']}: "
                    f"{item['Result']}"
                )

        else:

            print(
                "- None recorded."
            )

    # ----------------------------------
    # Replay Decision
    # ----------------------------------
    def replay_decision(self):

        if not self.system.decisions:

            print(
                "\nNo decisions available."
            )

            return

        print(
            "\n========== REPLAY DECISION ==========\n"
        )

        decision_id = input(
            "Decision ID: "
        ).strip()

        self.system.display_replay(
            decision_id
        )

    # ----------------------------------
    # Main Menu
    # ----------------------------------
    def menu(self):

        while True:

            print("\n" + "=" * 65)

            print(
                "                 DECISION REPLAY"
            )

            print("=" * 65)

            print("1. Create Decision")
            print("2. Add Decision-Time Information")
            print("3. Add Original Reasoning")
            print("4. Add Expected Outcome")
            print("5. Add Actual Outcome")
            print("6. Add Manual Lesson")
            print("7. View Decisions")
            print("8. View Decision Details")
            print("9. Replay Decision")
            print("10. Exit")

            choice = input(
                "\nEnter Choice: "
            ).strip()

            if choice == "1":

                self.create_decision()

            elif choice == "2":

                self.add_information()

            elif choice == "3":

                self.add_reasoning()

            elif choice == "4":

                self.add_expected_outcome()

            elif choice == "5":

                self.add_actual_outcome()

            elif choice == "6":

                self.add_lesson()

            elif choice == "7":

                self.view_decisions()

            elif choice == "8":

                self.view_details()

            elif choice == "9":

                self.replay_decision()

            elif choice == "10":

                print(
                    "\nThank you for using "
                    "DecisionReplay."
                )

                break

            else:

                print(
                    "\nInvalid choice. Please try again."
                )


# ----------------------------------
# Main
# ----------------------------------

if __name__ == "__main__":

    studio = DecisionReplayStudio()

    studio.menu()
