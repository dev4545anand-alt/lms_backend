from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework import permissions,authentication
from rest_framework.response import Response

# Create your views here.
from rest_framework.generics import ListAPIView
from course_management.models import Course
from course_management.serializers import CourseSerializers



class CourseListCreateView(APIView):

    permission_classes=[permissions.IsAuthenticated]

    authentication_classes = [authentication.TokenAuthentication]


    def get(self,request):

        qs = Course.objects.filter(trainer = request.user)

        serializer_instance = CourseSerializers(qs,many=True)

        return Response (serializer_instance.data)

    def post(self,request):

        form_data =request.data

        serializer_instance =CourseSerializers(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(trainer=request.user)

            return Response(serializer_instance.data)

        else:

            return Response (serializer_instance.errors)


class CourseRetrieveUpdateDeleteView(APIView):

    permission_classes=[permissions.IsAuthenticated]

    authentication_classes=[authentication.TokenAuthentication]

    def get(self,request,pk=None):

        qs = get_object_or_404(Course,id=pk)

        serializer_instance = CourseSerializers(qs)

        return Response(serializer_instance.data)



    def put(self,request,pk=None):

        
        form_data = request.data

        instance = get_object_or_404(Course,id=pk)

        serrializer_instance= CourseSerializers(data=form_data,instance=instance)

        if serrializer_instance.is_valid():

            serrializer_instance.save()

            return Response(serrializer_instance.data)

        else:

            return Response(serrializer_instance.errors)


    def delete(self,request,pk=None):

        instance = get_object_or_404(Course,id=pk)

        self.check_object_permissions

        instance.delete()

        return Response({"message":"deleted"})




    



