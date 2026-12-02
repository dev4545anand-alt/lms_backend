from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import permissions,authentication
from review_management.models import Review
from review_management.serializers import ReviewSerializers
# Create your views here.
class ReviewCreateView(CreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = ReviewSerializers

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class ReviewListView(ListAPIView):

    queryset = Review.objects.all()

    authentication_classes =[authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = ReviewSerializers

class ReviewRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    queryset= Review.objects.all()

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = ReviewSerializers

    def get_queryset(self):
        return Review.objects.filter(student=self.request.user)