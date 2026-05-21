from django.contrib import admin
from .models import People,sumelekler,Teacher,fezot,oyponmi

# Register your models here.
class PeopleAdmin(admin.ModelAdmin):
    list_display = ('name')
admin.site.register(People)
admin.site.register(sumelekler)
admin.site.register(Teacher)
admin.site.register(fezot)
admin.site.register(oyponmi)