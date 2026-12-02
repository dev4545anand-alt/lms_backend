from rest_framework import serializers
from entrollement_management.models import Enrollment
from course_management.serializers import Course
from course_management.serializers import CourseSerializers



class EnrollmentSerializers(serializers.ModelSerializer):

    student = serializers.StringRelatedField(read_only=True)

    course = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id","student","course","enrlled_at",]

    def get_course(self,obj):

        course_object = Course.objects.get(id=obj.course_id)

        serializer_instance = CourseSerializers(course_object)

        return serializer_instance.data

