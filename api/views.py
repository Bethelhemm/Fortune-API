import random
from rest_framework.response import Response
from rest_framework.decorators import api_view

fortunes = {
    "funny": [
        "Debugging: removing the needles from the haystack.",
        "You will discover print statements are your best friends.",
        "Coffee is your true partner."
    ],
    "motivational": [
        "Every bug you fix is a step closer to mastery.",
        "Keep going — your code is better than you think.",
        "Progress > perfection."
    ],
    "programming": [
        "Your semicolons will align today.",
        "A merge conflict will resolve peacefully.",
        "Your pull request will be accepted without changes!"
    ]
}

@api_view(["GET"])
def home(request):
    return Response({"message": "Welcome to the Fortune Cookie API 🍪"})

@api_view(["GET"])
def fortune(request):
    all_fortunes = sum(fortunes.values(), [])
    return Response({"fortune": random.choice(all_fortunes)})

@api_view(["GET"])
def fortune_by_category(request, category):
    if category not in fortunes:
        return Response({"error": "Category not found"}, status=404)
    return Response({
        "category": category,
        "fortune": random.choice(fortunes[category])
    })
