from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView

from rest_framework import authentication,permissions

from accounts.serializers import Trainerserializer,Trainerprofileserializer,StudentSerializer,StudentProfileSerializer
from accounts.models import TrainerProfile,StudentProfile



# Create your views here.

class TrainerSignupView(CreateAPIView):

    serializer_class = Trainerserializer





class TrainerProfileRetrieveUpdateView(APIView):

    authentication_classes =[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        auth_user = request.user

        qs = TrainerProfile.objects.get(user=auth_user)

        serializer_instance = Trainerprofileserializer(qs)

        return Response(serializer_instance.data)
    
    def put(self,request):

        form_data = request.data

        instance = TrainerProfile.objects.get(user=request.user)

        serializer_instance = Trainerprofileserializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class StudentSignupView(CreateAPIView):

    serializer_class = StudentSerializer



        
class StudentProfileRetrieveUpdateView(RetrieveAPIView,UpdateAPIView):

    serializer_class=StudentProfileSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes= [permissions.IsAuthenticated]

    def get_object(self):
        return StudentProfile.objects.get(user=self.request.user) 
    