from django.db import models
from datetime import datetime

class People(models.Model):
    name = models.CharField(max_length=100,db_index=True,help_text='Bul  jerge atindi jazasan')
    surname = models.CharField(max_length=100,default='sumelek')
    age = models.IntegerField()
    brend = models.CharField(max_length=100,help_text='jazbasanda boladi',blank=True)
    carmodel = models.CharField(max_length=100,help_text='jazbasanda boladi',blank=True)
    nomer = models.CharField(max_length=100,help_text='+998-90-703-36-36',blank=True)
    a = (
        ('cs2','CS2'),
        ('pubg','PUBG'),
        ('gta','GTA')
    )
    game = models.CharField(max_length=100,help_text='birewin tanla',choices=a)
    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=100,db_index=True,help_text='Bul  jerge atindi jazasango')
    surname = models.CharField(max_length=100,default='sumelek')
    age = models.IntegerField()
    brend = models.CharField(max_length=100,help_text='jazbasanda boladi',blank=True)
    carmodel = models.CharField(max_length=100,help_text='jazbasanda boladi',blank=True)
    nomer = models.CharField(max_length=100,help_text='+998-90-703-36-36',blank=True)
    b = (
        ('shimbay','SHIMBAY'),
        ('qaraozek','QARAOZEK'),
        ('nukus','NUKUS')
    )
    qala = models.CharField(max_length=100,help_text='birewin tanla',choices=b)
    def __str__(self):
        return self.name

class sumelekler(models.Model):
    name = models.CharField(max_length=100,db_index=True,help_text='Bul  jerge atindi jazasan sumelegi')
    surname = models.CharField(max_length=100,default='EEE sumelek familiya jazasan')
    age = models.IntegerField()
    brend = models.CharField(max_length=100)
    carmodel = models.CharField(max_length=100)
    nomer = models.CharField(max_length=100)
    game = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class fezot(models.Model):
    name = models.CharField(max_length=100,db_index=True,help_text='Atindi kirit')
    surname = models.CharField(max_length=100)
    age = models.IntegerField()
    brend = models.CharField(max_length=100)
    carmodel = models.CharField(max_length=100)
    nomer = models.CharField(max_length=100)
    game = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class oyponmi(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    age = models.IntegerField()
    brend = models.CharField(max_length=100)
    carmodel = models.CharField(max_length=100)
    nomer = models.CharField(max_length=100)
    game = models.CharField(max_length=100)
    def __str__(self):
        return self.name
