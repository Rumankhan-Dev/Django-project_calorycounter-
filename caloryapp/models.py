from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    def __str__(self):
        return self.username


class ProfileModel(models.Model):
    GENDER = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER)
    height = models.FloatField()
    weight = models.FloatField()
    required_calories = models.FloatField(default=0)

    def __str__(self):
        return self.name


class DailyCalories(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    calorie_consumed = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.item_name