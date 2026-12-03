from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Dealer, Review, CarMake
from .serializers import DealerSerializer, ReviewSerializer, RegisterSerializer, CarMakeSerializer

@api_view(["GET"])
@permission_classes([AllowAny])
def dealers(request):
    qs = Dealer.objects.all().order_by("id")
    state = request.query_params.get("state")
    if state: qs = qs.filter(state__iexact=state)
    return Response(DealerSerializer(qs, many=True).data)

@api_view(["GET"])
@permission_classes([AllowAny])
def dealer_detail(request, dealer_id):
    try: dealer = Dealer.objects.get(pk=dealer_id)
    except Dealer.DoesNotExist: return Response({"error":"Dealer not found"}, status=404)
    return Response(DealerSerializer(dealer).data)

@api_view(["GET"])
@permission_classes([AllowAny])
def dealer_reviews(request, dealer_id):
    qs = Review.objects.filter(dealer_id=dealer_id).order_by("-created_at")
    return Response(ReviewSerializer(qs, many=True).data)

@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({"message":"User registered", "username":user.username}, status=201)
    return Response(serializer.errors, status=400)

@api_view(["POST"])
@permission_classes([AllowAny])
def login_user(request):
    user = authenticate(request, username=request.data.get("username"), password=request.data.get("password"))
    if user is None: return Response({"error":"Invalid username or password"}, status=400)
    login(request, user)
    return Response({"message":"Login successful", "username":user.username})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_user(request):
    logout(request)
    return Response({"message":"Logout successful"})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_review(request):
    data = request.data.copy()
    data["user"] = request.user.id
    serializer = ReviewSerializer(data=data)
    if serializer.is_valid():
        review = Review.objects.create(
            dealer_id=serializer.validated_data["dealer"].id,
            user=request.user,
            rating=serializer.validated_data["rating"],
            text=serializer.validated_data["text"])
        return Response(ReviewSerializer(review).data, status=201)
    return Response(serializer.errors, status=400)

@api_view(["GET"])
@permission_classes([AllowAny])
def car_makes(request):
    return Response(CarMakeSerializer(CarMake.objects.all(), many=True).data)

@api_view(["POST"])
@permission_classes([AllowAny])
def analyze_review(request):
    text = (request.data.get("text") or "").lower()
    positive = ["fantastic", "great", "excellent", "good", "amazing", "wonderful", "friendly", "fast"]
    negative = ["bad", "poor", "terrible", "slow", "rude", "awful", "worst"]
    score = sum(word in text for word in positive) - sum(word in text for word in negative)
    sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return Response({"text": request.data.get("text", ""), "sentiment": sentiment, "score": score})
