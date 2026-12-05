from knowledge_base import KNOWLEDGE_BASE


def get_course_recommendations() -> list[str]:
    return [course["title"] for course in KNOWLEDGE_BASE[:3]]


def build_demo_booking(phone_number: str, course_name: str | None = None) -> dict:
    course = course_name or get_course_recommendations()[0]
    return {
        "student_name": "Demo Student",
        "phone_number": phone_number,
        "course_name": course,
        "status": "booked",
        "source": "ai_call_simulator",
    }
