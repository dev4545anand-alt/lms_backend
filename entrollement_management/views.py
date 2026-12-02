from django.shortcuts import render,get_object_or_404
from rest_framework.generics import ListAPIView,CreateAPIView
from rest_framework import permissions,authentication
from entrollement_management.serializers import EnrollmentSerializers
from entrollement_management.models import Enrollment
from entrollement_management.models import Course
# Create your views here.
class EntrollmentListView(ListAPIView):

    permission_classes =[permissions.IsAuthenticated]
    authentication_classes = [authentication.TokenAuthentication]

    serializer_class = EnrollmentSerializers



    def get_queryset(self):
         return Enrollment.objects.filter(student=self.request.user)


class EntrollmentCreateView(CreateAPIView):

    authentication_classes= [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = EnrollmentSerializers


    def perform_create(self, serializer):
    
            course_id = self.kwargs.get("pk")
    
            course_objects = get_object_or_404(Course,id=course_id)

            serializer.save(student=self.request.user,course=course_objects)
    
    