from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student, Task, Marks
from .serializers import TaskSerializer, MarksSerializer, StudentSerializer, Task_data_serializer,  StudentTaskSerializer
from rest_framework.permissions import IsAuthenticated

class StudentAPI(APIView):

    permission_classes=[IsAuthenticated]

    def get(self, request, student_id=None):

        
        if student_id:
            student=Student.objects.get(id=student_id)
            student_data=StudentTaskSerializer(student)
            return Response(student_data.data)
        else:
            students=Student.objects.all()
            student_data=StudentTaskSerializer(students, many=True)
            return Response(student_data.data)
    
    
    def post(self, request):
        student=StudentTaskSerializer(data=request.data)
        if student.is_valid():
            student.save()
            return Response("Student created successfully")
        else:
            return Response(student.errors)
    
    def put(self, request, student_id):
        student=Student.objects.get(id=student_id)
        serialized_student=StudentTaskSerializer(student, data=request.data)
        if serialized_student.is_valid():
            serialized_student.save()
            return Response("Student updated successfully")
        else:
            return Response(serialized_student.errors)
    
    def delete(self, request, student_id):
        student=Student.objects.get(id=student_id)
        student.delete()
        return Response("Student deleted successfully")
    
    # def get(self, request):
    #     students=Student.objects.all()
    #     student_list=[]
    #     for student in students:
    #         student_data={'name':student.name, 'age':student.age}
    #         student_list.append(student_data)
    #     return Response(student_list)
    
    # def post(self, request):
    #     print(request.data)
    #     new_student=Student(name=request.data['name'], age=request.data['age']) 
    #     new_student.save()
    #     return Response("API is working")
    
    # def put(self, request, student_id):
    #     student_data=Student.objects.filter(id=student_id)
    #     student_data.update(name=request.data['name'], age=request.data['age'])
    #     return Response("Data updated successfully")


    
    # def delete(self, request, student_id):
    #     student_id=Student.objects.get(id=student_id)
    #     student_id.delete()
    #     return Response("Data deleted successfully")

class TaskAPI(APIView):
    
    def post(self, request):
        
        task=Task_data_serializer(data=request.data)
        if task.is_valid():
            task.save()
            return Response("Task created successfully")
        else:
            return Response(task.errors)
    
    def get(self, request, task_id=None):

        if task_id is None:  
        # Return all tasks
            tasks = Task.objects.all()
            serializer = Task_data_serializer(tasks, many=True)
            return Response(serializer.data, status=200)
    
        else:
        # Return one task
            try:
                task = Task.objects.get(id=task_id)
            except Task.DoesNotExist:
                return Response({"error": "Task not found"}, status=404)

            serializer = Task_data_serializer(task)
            return Response(serializer.data, status=200)

    
        
    def patch(self, request, task_id):
        task=Task.objects.get(id=task_id)
        serialized_task=Task_data_serializer(task, data=request.data, partial=True)
        if serialized_task.is_valid():
            serialized_task.save()
            return Response("Task updated successfully")
        else:
            return Response(serialized_task.errors)
    
    def delete(self, request, task_id):
        task=Task.objects.get(id=task_id)
        task.delete()
        return Response("Task deleted successfully")
    
class MarkView(APIView):

    def get(self, request, id=None):

        if id:

            marks=Marks.objects.get(id=id)
            marks_data=MarksSerializer(marks)
            return Response(marks_data.data)
        else:
            marks=Marks.objects.all()
            marks_data=MarksSerializer(marks, many=True)
            return Response(marks_data.data)

    def post(self, request):

        total=request.data['tamil']+request.data['english']+request.data['maths']+request.data['science']+request.data['social']
        average=total/5
        passed=all(mark>=35 for mark in [request.data['tamil'], request.data['english'], request.data['maths'], request.data['science'], request.data['social']])

        marks=Marks(
            tamil=request.data['tamil'],
            english=request.data['english'],
            maths=request.data['maths'],
            science=request.data['science'],
            social=request.data['social'],
            total=total,
            average=average,
            passed=passed
        )
        marks.save()
        return Response("Marks record created successfully")
    
    def put(self, request, id):

        marks=Marks.objects.get(id=id)

        total=request.data['tamil']+request.data['english']+request.data['maths']+request.data['science']+request.data['social']
        average=total/5
        passed=all(mark>=35 for mark in [request.data['tamil'], request.data['english'], request.data['maths'], request.data['science'], request.data['social']])

        marks.tamil=request.data['tamil']
        marks.english=request.data['english']
        marks.maths=request.data['maths']
        marks.science=request.data['science']
        marks.social=request.data['social']
        marks.total=total
        marks.average=average
        marks.passed=passed

        marks.save()
        return Response("Marks record updated successfully")
    
    def delete(self, request, id):
        marks=Marks.objects.get(id=id)
        marks.delete()
        return Response("Marks record deleted successfully")

    def patch(self, request, id):
        marks=Marks.objects.get(id=id)

        for field, value in request.data.items():
            setattr(marks, field, value)

        total=marks.tamil + marks.english + marks.maths + marks.science + marks.social
        average=total/5
        passed=all(mark>=35 for mark in [marks.tamil, marks.english, marks.maths, marks.science, marks.social])

        marks.total=total
        marks.average=average
        marks.passed=passed

        marks.save()
        return Response("Marks record partially updated successfully")


    
