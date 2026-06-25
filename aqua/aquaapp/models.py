from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    sirName = models.CharField(max_length=100)
    phoneNumber = models.IntegerField()
    birthday = models.DateField()
    gender = models.ForeignKey('Gender', on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    loginType = models.ForeignKey('UserType', on_delete=models.CASCADE)

class UserType(models.Model):
    name = models.CharField(max_length=100)

class Gender(models.Model):
    name = models.CharField(max_length=100)

class Category(models.Model):
    name = models.CharField(max_length=100)