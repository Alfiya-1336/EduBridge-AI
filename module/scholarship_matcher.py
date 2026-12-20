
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


def match_scholarships(student):

    scholarships = load_scholarships()
    print("Total scholarships loaded:", len(scholarships))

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

        # State, category, gender and education level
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

            if actual in allowed:
                reasons.append(f"{label} matched")
            else:
                failed.append(f"{label} does not match")

        # Numeric eligibility rules
        numeric_rules = [
            ("min_income", "income", "Income", "min"),
            ("max_income", "income", "Income", "max"),
            ("min_percentage", "percentage", "Percentage", "min"),
            ("min_year", "year", "Academic year", "min"),
            ("max_year", "year", "Academic year", "max")
        ]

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

            elif rule == "max" and value > limit:
                failed.append(f"{label} exceeds maximum")

            else:
                message = f"{label} condition matched"

                if message not in reasons:
                    reasons.append(message)

        # Additional official eligibility conditions
        extra = scheme.get("additional_criteria", "").strip()

        if extra:
            verification.append(extra)

        # Blank numeric criteria are not fully verified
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


# Test the scholarship matcher
if __name__ == "__main__":

    student = {
        "course": "B.Sc. IT",
        "education_level": "Post Matric",
        "state": "Maharashtra",
        "category": "OBC",
        "gender": "Female",
        "income": 180000,
        "percentage": 82,
        "year": 2
        }

    result = match_scholarships(student)

    for group, scholarships in result.items():

        print("\n" + "=" * 45)
        print(group.upper())
        print("=" * 45)

        for item in scholarships:
            print("\nScholarship:", item["name"])
            print("Status:", item["status"])
            print("Benefit:", item["benefit"])
            print("Reasons:", ", ".join(item["reasons"]))
            print("Failed:", ", ".join(item["failed"]))
            print("Missing:", ", ".join(item["missing"]))
            print("Verify:", ", ".join(item["verification"]))
            print("Apply:", item["official_url"])
