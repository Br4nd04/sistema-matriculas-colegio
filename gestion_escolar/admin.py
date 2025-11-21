from django.contrib import admin
from .models import Apoderado, Alumno, AnioEscolar, Aula, Matricula

admin.site.register(Apoderado)
admin.site.register(Alumno)
admin.site.register(AnioEscolar)
admin.site.register(Aula)
admin.site.register(Matricula)