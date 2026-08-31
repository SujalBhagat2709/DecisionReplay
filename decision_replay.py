"""
DecisionReplay
--------------
File: decision_replay.py

Purpose
-------
DecisionReplay records decisions as they were made, preserves
the information available at that time, and later compares
the expected outcome with the actual outcome.

The important principle is:

    Do not judge an old decision only using information
    that became available later.

DecisionReplay separates:

- Decision-time information
- Decision reasoning
- Expected outcome
- Actual outcome
- Outcome difference
- Lessons learned

Example:

Decision:
Choose Supplier A

Information available at decision time:
- Cost: ₹80,000
- Delivery time: 5 days
- Reliability: 90%

Expected:
Delivery within 5 days

Actual:
Delivery took 8 days

Replay:
Expected vs Actual
        ↓
Outcome Difference
        ↓
Lesson
"""


class DecisionReplay:

    def __init__(self):

        self.decisions = []

    # ----------------------------------
    # Create Decision
    # ----------------------------------
    def create_decision(
            self,
            decision_id,
            title,
            decision_maker,
            context,
            chosen_option,
            decision_date):

        decision = {

            "ID":
                decision_id,

            "Title":
                title,

            "Decision Maker":
                decision_maker,

            "Context":
                context,

            "Chosen Option":
                chosen_option,

            "Decision Date":
                decision_date,

            "Information":
                [],

            "Reasoning":
                [],

            "Expected Outcomes":
                [],

            "Actual Outcomes":
                [],

            "Lessons":
                []

        }

        self.decisions.append(
            decision
        )

        return decision

    # ----------------------------------
    # Find Decision
    # ----------------------------------
    def find_decision(
            self,
            decision_id):

        for decision in self.decisions:

            if decision["ID"] == decision_id:

                return decision

        return None

    # ----------------------------------
    # Add Decision-Time Information
    # ----------------------------------
    def add_information(
            self,
            decision_id,
            factor,
            value,
            importance="medium"):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            return None

        information = {

            "Factor":
                factor,

            "Value":
                value,

            "Importance":
                importance.lower()

        }

        decision[
            "Information"
        ].append(
            information
        )

        return information

    # ----------------------------------
    # Add Reasoning
    # ----------------------------------
    def add_reasoning(
            self,
            decision_id,
            reason):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            return None

        decision[
            "Reasoning"
        ].append(
            reason
        )

        return reason

    # ----------------------------------
    # Add Expected Outcome
    # ----------------------------------
    def add_expected_outcome(
            self,
            decision_id,
            outcome,
            target):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            return None

        expected = {

            "Outcome":
                outcome,

            "Target":
                target

        }

        decision[
            "Expected Outcomes"
        ].append(
            expected
        )

        return expected

    # ----------------------------------
    # Add Actual Outcome
    # ----------------------------------
    def add_actual_outcome(
            self,
            decision_id,
            outcome,
            result):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            return None

        actual = {

            "Outcome":
                outcome,

            "Result":
                result

        }

        decision[
            "Actual Outcomes"
        ].append(
            actual
        )

        return actual

    # ----------------------------------
    # Compare Outcomes
    # ----------------------------------
    def compare_outcomes(
            self,
            decision):

        expected = (
            decision["Expected Outcomes"]
        )

        actual = (
            decision["Actual Outcomes"]
        )

        comparison = []

        actual_map = {}

        for item in actual:

            key = item[
                "Outcome"
            ].strip().lower()

            actual_map[key] = (
                item["Result"]
            )

        for item in expected:

            key = item[
                "Outcome"
            ].strip().lower()

            actual_result = (
                actual_map.get(key)
            )

            if actual_result is None:

                status = "No Actual Result"

            elif str(
                    actual_result
            ).strip().lower() == str(
                    item["Target"]
            ).strip().lower():

                status = "Met"

            else:

                status = "Different"

            comparison.append({

                "Outcome":
                    item["Outcome"],

                "Expected":
                    item["Target"],

                "Actual":
                    actual_result,

                "Status":
                    status

            })

        # Actual outcomes that were not
        # included in the original expectation.
        expected_names = {

            item["Outcome"].strip().lower()

            for item in expected

        }

        for item in actual:

            key = item[
                "Outcome"
            ].strip().lower()

            if key not in expected_names:

                comparison.append({

                    "Outcome":
                        item["Outcome"],

                    "Expected":
                        None,

                    "Actual":
                        item["Result"],

                    "Status":
                        "Unexpected Outcome"

                })

        return comparison

    # ----------------------------------
    # Calculate Outcome Score
    # ----------------------------------
    def calculate_outcome_score(
            self,
            decision):

        comparison = (
            self.compare_outcomes(
                decision
            )
        )

        if not comparison:

            return 0

        met = 0

        evaluated = 0

        for item in comparison:

            if item["Expected"] is None:

                continue

            evaluated += 1

            if item["Status"] == "Met":

                met += 1

        if evaluated == 0:

            return 0

        score = (

            met
            /
            evaluated

        ) * 100

        return round(
            score,
            2
        )

    # ----------------------------------
    # Determine Decision Outcome
    # ----------------------------------
    def determine_outcome(
            self,
            decision):

        comparison = (
            self.compare_outcomes(
                decision
            )
        )

        if not comparison:

            return "Outcome Not Recorded"

        expected_items = [

            item

            for item in comparison

            if item["Expected"] is not None

        ]

        if not expected_items:

            return "Outcome Not Recorded"

        met = sum(

            1

            for item in expected_items

            if item["Status"] == "Met"

        )

        if met == len(expected_items):

            return "Expected Outcome Achieved"

        if met > 0:

            return "Partially Achieved"

        return "Expected Outcome Missed"

    # ----------------------------------
    # Add Lesson
    # ----------------------------------
    def add_lesson(
            self,
            decision_id,
            lesson):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            return None

        decision[
            "Lessons"
        ].append(
            lesson
        )

        return lesson

    # ----------------------------------
    # Generate Lessons
    # ----------------------------------
    def generate_lessons(
            self,
            decision):

        comparison = (
            self.compare_outcomes(
                decision
            )
        )

        lessons = []

        for item in comparison:

            if item["Status"] == "Different":

                lessons.append(

                    f"The expected value for "
                    f"'{item['Outcome']}' was "
                    f"'{item['Expected']}', but "
                    f"the actual result was "
                    f"'{item['Actual']}'."

                )

            elif item["Status"] == "Unexpected Outcome":

                lessons.append(

                    f"An outcome was observed "
                    f"that was not explicitly "
                    f"recorded in the original "
                    f"expectations: "
                    f"'{item['Outcome']}'."

                )

            elif item["Status"] == "No Actual Result":

                lessons.append(

                    f"No actual result was recorded "
                    f"for '{item['Outcome']}'."

                )

        return lessons

    # ----------------------------------
    # Analyze Decision
    # ----------------------------------
    def analyze_decision(
            self,
            decision):

        comparison = (
            self.compare_outcomes(
                decision
            )
        )

        outcome_score = (
            self.calculate_outcome_score(
                decision
            )
        )

        outcome_status = (
            self.determine_outcome(
                decision
            )
        )

        generated_lessons = (
            self.generate_lessons(
                decision
            )
        )

        return {

            "Decision ID":
                decision["ID"],

            "Title":
                decision["Title"],

            "Decision Maker":
                decision["Decision Maker"],

            "Decision Date":
                decision["Decision Date"],

            "Chosen Option":
                decision["Chosen Option"],

            "Information Count":
                len(
                    decision["Information"]
                ),

            "Reason Count":
                len(
                    decision["Reasoning"]
                ),

            "Expected Outcomes":
                len(
                    decision["Expected Outcomes"]
                ),

            "Actual Outcomes":
                len(
                    decision["Actual Outcomes"]
                ),

            "Outcome Score":
                outcome_score,

            "Outcome Status":
                outcome_status,

            "Comparison":
                comparison,

            "Generated Lessons":
                generated_lessons

        }

    # ----------------------------------
    # Display Decision Replay
    # ----------------------------------
    def display_replay(
            self,
            decision_id):

        decision = self.find_decision(
            decision_id
        )

        if not decision:

            print(
                "\nDecision not found."
            )

            return

        result = self.analyze_decision(
            decision
        )

        print(
            "\n========== DECISION REPLAY ==========\n"
        )

        print(
            f"Decision: "
            f"{result['Title']}"
        )

        print(
            f"Decision Maker: "
            f"{result['Decision Maker']}"
        )

        print(
            f"Decision Date: "
            f"{result['Decision Date']}"
        )

        print(
            f"Chosen Option: "
            f"{result['Chosen Option']}"
        )

        print(
            "\nOriginal Context:"
        )

        print(
            decision["Context"]
        )

        print(
            "\nInformation Available "
            "When Decision Was Made:"
        )

        if decision["Information"]:

            for item in decision[
                    "Information"]:

                print(
                    f"- {item['Factor']}: "
                    f"{item['Value']} "
                    f"({item['Importance']})"
                )

        else:

            print(
                "- No information recorded."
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
                "- No reasoning recorded."
            )

        print(
            "\nExpected vs Actual:"
        )

        if result["Comparison"]:

            for item in result[
                    "Comparison"]:

                print(
                    f"\n{item['Outcome']}"
                )

                print(
                    f"  Expected: "
                    f"{item['Expected']}"
                )

                print(
                    f"  Actual: "
                    f"{item['Actual']}"
                )

                print(
                    f"  Status: "
                    f"{item['Status']}"
                )

        else:

            print(
                "- No outcomes available."
            )

        print(
            f"\nOutcome Score: "
            f"{result['Outcome Score']}%"
        )

        print(
            f"Outcome Status: "
            f"{result['Outcome Status']}"
        )

        print(
            "\nLessons:"
        )

        lessons = (
            result["Generated Lessons"]
        )

        if lessons:

            for lesson in lessons:

                print(
                    f"- {lesson}"
                )

        elif decision["Lessons"]:

            for lesson in decision[
                    "Lessons"]:

                print(
                    f"- {lesson}"
                )

        else:

            print(
                "- No lessons generated."
            )


# ----------------------------------
# Example
# ----------------------------------

if __name__ == "__main__":

    system = DecisionReplay()

    # ----------------------------------
    # Create Decision
    # ----------------------------------

    system.create_decision(

        "D001",

        "Choose Delivery Supplier",

        "Operations Manager",

        "The company needed a supplier "
        "for a high-priority customer order.",

        "Supplier A",

        "1 September 2026"

    )

    # ----------------------------------
    # Information Available
    # At Decision Time
    # ----------------------------------

    system.add_information(

        "D001",

        "Supplier A Cost",

        "₹80,000",

        "high"

    )

    system.add_information(

        "D001",

        "Supplier A Delivery Time",

        "5 days",

        "high"

    )

    system.add_information(

        "D001",

        "Supplier A Reliability",

        "90%",

        "medium"

    )

    # ----------------------------------
    # Original Reasoning
    # ----------------------------------

    system.add_reasoning(

        "D001",

        "Supplier A had the lowest quoted "
        "cost among the shortlisted suppliers."

    )

    system.add_reasoning(

        "D001",

        "The recorded delivery estimate "
        "was within the required timeframe."

    )

    # ----------------------------------
    # Expected Outcomes
    # ----------------------------------

    system.add_expected_outcome(

        "D001",

        "Delivery Time",

        "5 days"

    )

    system.add_expected_outcome(

        "D001",

        "Delivery Reliability",

        "90%"

    )

    # ----------------------------------
    # Actual Outcomes
    # ----------------------------------

    system.add_actual_outcome(

        "D001",

        "Delivery Time",

        "8 days"

    )

    system.add_actual_outcome(

        "D001",

        "Delivery Reliability",

        "75%"

    )

    # ----------------------------------
    # Replay Decision
    # ----------------------------------

    system.display_replay(
        "D001"
    )
