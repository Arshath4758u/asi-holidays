from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .faq_matching import best_faq
from .models import FAQ, PolicyPage, SiteSettings
from .serializers import PolicyPageSerializer, SiteSettingsSerializer


class SiteSettingsView(APIView):
    def get(self, request):
        return Response(SiteSettingsSerializer(SiteSettings.load()).data)


class PolicyListView(APIView):
    def get(self, request):
        return Response(PolicyPageSerializer(PolicyPage.objects.all(), many=True).data)


class FAQView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "faq"

    def post(self, request):
        question = str(request.data.get("question", ""))[:300].strip()
        if len(question) < 3:
            return Response({"question": ["Please ask a short question."]}, status=status.HTTP_400_BAD_REQUEST)
        match = best_faq(question, FAQ.objects.filter(is_approved=True))
        if match:
            return Response({"matched": True, "question": match.question, "answer": match.answer})
        return Response({
            "matched": False,
            "message": "We don't have an approved answer for that yet. A consultant can answer on WhatsApp.",
        })
