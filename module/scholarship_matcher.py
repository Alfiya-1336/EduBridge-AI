
import csv
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "scholarships.csv"


def load_scholarships():
    with open(FILE_PATH, "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def normalize(value):
    return str(value or "").strip().casefold()


def education_matches(required, actual):
    required = normalize(required)
    actual = normalize(actual)

    if required == actual:
        return True

    higher_levels = {
        "higher education",
        "undergraduate",
        "postgraduate",
        "graduation",
        "degree",
        "diploma"
    }

    if required == "post matric":
        return actual in higher_levels

    if required == "higher education":
        return actual in higher_levels

    return False


def match_scholarships(student):

    scholarships = load_scholarships()

    results = {
        "matched": [],
        "not_matched": [],
        "missing_information": [],
        "needs_verification": []
    }

    # Validate numeric student inputs
    for field, minimum, maximum in [
        ("income", 0, None),
        ("percentage", 0, 100),
        ("year", 1, None)
    ]:
        value = student.get(field)

        if value is None or value == "":
            continue

        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid {field}")

        if not math.isfinite(value) or value < minimum:
            raise ValueError(f"Invalid {field}")

        if maximum is not None and value > maximum:
            raise ValueError(f"Invalid {field}")

        if field == "year" and not value.is_integer():
            raise ValueError("Year must be a whole number")

    for scheme in scholarships:

        reasons = []
        failed = []
        missing = []
        verification = []

        # Basic eligibility conditions
        fields = [
            ("state", "state", "Domicile state"),
            ("category", "category", "Category"),
            ("gender", "gender", "Gender"),
            ("course", "education_level", "Education level")
        ]

        for csv_field, student_field, label in fields:

            required = normalize(scheme.get(csv_field))
            actual = normalize(student.get(student_field))

            if required == "any":
                continue

            if required in ("", "check rules"):
                verification.append(f"Verify {label}")
                continue

            if not actual:
                missing.append(label)
                continue

            allowed = [
                normalize(x) for x in required.split("|")
            ]

            if actual in allowed or (
                csv_field == "course"
                and education_matches(required, actual)
            ):
                reasons.append(f"{label} matched")

            else:
                failed.append(f"{label} does not match")

        # Numeric eligibility conditions
        numeric_rules = [
            ("min_income", "income", "Income", "min"),
            ("max_income", "income", "Income", "max"),
            ("min_percentage", "percentage", "Percentage", "min"),
            ("min_year", "year", "Academic year", "min"),
            ("max_year", "year", "Academic year", "max")
        ]

        numeric_passed = set()
        numeric_failed = set()

        for csv_field, student_field, label, rule in numeric_rules:

            limit = scheme.get(csv_field, "").strip()

            if not limit:
                continue

            value = student.get(student_field)

            if value is None or value == "":
                if label not in missing:
                    missing.append(label)
                continue

            value = float(value)
            limit = float(limit)

            if rule == "min" and value < limit:
                failed.append(f"{label} below minimum")
                numeric_failed.add(label)

            elif rule == "max" and value > limit:
                failed.append(f"{label} exceeds maximum")
                numeric_failed.add(label)

            else:
                numeric_passed.add(label)

        # Add successful numeric reasons only
        # when no condition for that field failed
        for label in ["Income", "Percentage", "Academic year"]:
            if (
                label in numeric_passed
                and label not in numeric_failed
            ):
                reasons.append(f"{label} condition matched")

        # Additional official eligibility conditions
        extra = scheme.get("additional_criteria", "").strip()

        if extra:
            verification.append(extra)

        # Unverified criteria
        if any(
            not scheme.get(field, "").strip()
            for field in [
                "max_income",
                "min_percentage",
                "min_year",
                "max_year"
            ]
        ):
            verification.append(
                "Check remaining official eligibility rules"
            )

        # Scholarship result
        result = {
            "scholarship_id": scheme["scholarship_id"],
            "name": scheme["name"],
            "provider": scheme["provider"],
            "benefit": scheme["benefit"],
            "documents": scheme["documents"].split("|"),
            "official_url": scheme["official_url"],
            "reasons": reasons,
            "failed": failed,
            "missing": missing,
            "verification": verification
        }

        if failed:
            result["status"] = "Not Matched"
            results["not_matched"].append(result)

        elif missing:
            result["status"] = "Missing Information"
            results["missing_information"].append(result)

        elif verification:
            result["status"] = "Potential Match"
            results["needs_verification"].append(result)

        else:
            result["status"] = "Matched"
            results["matched"].append(result)

    return results


# Automatic testing
def run_tests():

    base_student = {
        "course": "B.Sc. IT",
        "education_level": "Post Matric",
        "state": "Maharashtra",
        "category": "OBC",
        "gender": "Female",
        "income": 180000,
        "percentage": 82,
        "year": 2
    }

    tests = [
        (
            "OBC Student",
            "OBC", 180000,
            "MH003", "needs_verification"
        ),
        (
            "SC Student",
            "SC", 150000,
            "MH001", "needs_verification"
        ),
        (
            "SC Freeship",
            "SC", 350000,
            "MH002", "needs_verification"
        ),
        (
            "High Income",
            "OBC", 900000,
            "MH003", "not_matched"
        ),
        (
            "Missing Income",
            "OBC", None,
            "MH003", "missing_information"
        ),
        (
            "Income Boundary",
            "SC", 250000,
            "MH001", "needs_verification"
        )
    ]

    passed = 0

    print("=" * 50)
    print("EDUBRIDGE AI - SCHOLARSHIP MATCHER TESTING")
    print("=" * 50)

    print("Total scholarships loaded:", len(load_scholarships()))
    print()

    for name, category, income, sid, group in tests:

        student = base_student.copy()
        student["category"] = category
        student["income"] = income

        results = match_scholarships(student)

        success = any(
            item["scholarship_id"] == sid
            for item in results[group]
        )

        if success:
            print(name, "- PASS")
            passed += 1

        else:
            print(name, "- FAIL")

    print()
    print("=" * 50)
    print(f"Tests Passed: {passed}/{len(tests)}")
    print("=" * 50)

    if passed == len(tests):
        print("ALL TESTS PASSED!")
    else:
        print("Some tests failed.")

    return passed == len(tests)


if __name__ == "__main__":
    if not run_tests():
        raise SystemExit(1)
