from rest_framework.serializers import ModelSerializer
from .models import *


class StudentSerializer(ModelSerializer):
    class Meta:
        model=Student
        fields='__all__'

class TaskSerializer(ModelSerializer):
    
    class Meta:
        model=Task
        fields='__all__'

class Task_data_serializer(ModelSerializer):

    stu_ref=StudentSerializer()

    class Meta:
        model=Task
        fields='__all__'

class MarksSerializer(ModelSerializer):
    class Meta:
        model=Marks
        fields='__all__'

class StudentTaskSerializer(ModelSerializer):

    all_task=TaskSerializer(many=True)

    class Meta:
        model=Student
        fields='__all__'
