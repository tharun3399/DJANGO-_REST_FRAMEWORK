from django.db import models

class Student(models.Model):
    
    age=models.IntegerField()
    name=models.CharField(max_length=100)

class Task(models.Model):

    stu_ref=models.ForeignKey(Student, null=True,related_name='all_task',on_delete=models.CASCADE)
    task_name=models.CharField(max_length=200)
    description=models.TextField()
    def __str__(self):
        return self.name

class Marks(models.Model):

    tamil=models.IntegerField()
    english=models.IntegerField()
    maths=models.IntegerField()
    science=models.IntegerField()
    social=models.IntegerField()    
    total=models.IntegerField()
    average=models.FloatField()
    passed=models.BooleanField()

    