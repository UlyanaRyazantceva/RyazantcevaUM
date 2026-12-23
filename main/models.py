from django.db import models

class User(models.Model):
    class Role(models.TextChoices):
        USER = 'user', 'user'
        ADMIN = 'admin', 'admin'
    login = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=150)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    email = models.EmailField(max_length=150)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.USER)
    class Meta:
        db_table = 'users'

class Application(models.Model): 
    class Room(models.TextChoices):
        AUDITORIUM = 'Аудитоория', 'Аудитоория'
        COWORKING = 'Коворкинг', 'Коворкинг'
        CINEMAHALL = 'Кинозал', 'Кинозал'
    class Payment(models.TextChoices):
        CASH = 'Наличными', ''
        PHONE = 'По номеру телефона', 'По номеру телефона'
        CARD = 'По карте', 'По карте'
    class Status(models.TextChoices):
        NEW = 'Новая', 'Новая'
        DATED = 'Мероприятие назначено', 'Мероприятие назначено'
        DONE = 'Мероприятие завершено', 'Мероприятие завершено'
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.CharField(max_length=20, choices=Room.choices, default=Room.AUDITORIUM)
    datetime = models.DateTimeField()
    payment = models.CharField(max_length=30, choices=Payment.choices, default=Payment.CASH)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.NEW)
    class Meta:
        db_table = 'applications'
