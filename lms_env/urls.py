"""
URL configuration for lms_env project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from rest_framework.authtoken.views import ObtainAuthToken

from accounts.views import TrainerSignupView,TrainerProfileRetrieveUpdateView,StudentSignupView,StudentProfileRetrieveUpdateView
from course_management.views import CourseListCreateView
from course_management.views import CourseRetrieveUpdateDeleteView
from module_management.views import ModuleCreateView,ModuleRetrieveUpdateDeleteView
from lesson_management.views import LessonCreateView,LessonRetrieveUpdateDestoryView
from entrollement_management.views import EntrollmentListView,EntrollmentCreateView
from review_management.views import ReviewCreateView,ReviewListView,RetrieveUpdateDestroyAPIView
urlpatterns = [
    path('admin/', admin.site.urls),
    
    #accounts
    path("trainer/signup/",TrainerSignupView.as_view()),
    path("token/",ObtainAuthToken.as_view()),

    path("trainer/profile/",TrainerProfileRetrieveUpdateView.as_view()),

    #course management
    path("course/",CourseListCreateView.as_view()),

    path("course/<int:pk>/",CourseRetrieveUpdateDeleteView.as_view()),


    #Module management
    path("course/<int:pk>/module/",ModuleCreateView.as_view()),
    path("module/<int:pk>/",ModuleRetrieveUpdateDeleteView.as_view()),

    #lesson management
    path("module/<int:pk>/lesson/",LessonCreateView.as_view()),
    path("lesson/<int:pk>/",LessonRetrieveUpdateDestoryView.as_view()),

    #student
    path("student/signup/",StudentSignupView.as_view()),
    path("student/profile/",StudentProfileRetrieveUpdateView.as_view()),

    #enrollment
    path("entrollment/",EntrollmentListView.as_view()),
    path("course/<int:pk>/entrollment/",EntrollmentCreateView.as_view()),

    #review
    path("review/",ReviewCreateView.as_view()),
    path("review-list/",ReviewListView.as_view()),
    path("review/<int:pk>/",RetrieveUpdateDestroyAPIView.as_view()),

    
]
