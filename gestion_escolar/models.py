from django.db import models

class Apoderado(models.Model):
    dni = models.CharField(max_length=8, unique=True)
    nombres = models.CharField(max_length=100)
    celular = models.CharField(max_length=9)

    def __str__(self):
        return f"{self.dni} - {self.nombres}"

class Alumno(models.Model):
    apoderado = models.ForeignKey(Apoderado, on_delete=models.CASCADE)
    dni = models.CharField(max_length=8, unique=True)
    nombres = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    
    def __str__(self):
        return self.nombres

class AnioEscolar(models.Model):
    anio = models.IntegerField(unique=True)
    activo = models.BooleanField(default=False)

    def __str__(self):
        return str(self.anio)

class Aula(models.Model):
    NIVEL_CHOICES = [('PRI', 'Primaria'), ('SEC', 'Secundaria')]
    anio = models.ForeignKey(AnioEscolar, on_delete=models.PROTECT)
    nivel = models.CharField(max_length=3, choices=NIVEL_CHOICES)
    grado = models.IntegerField()
    seccion = models.CharField(max_length=1)
    vacantes = models.IntegerField(default=30)

    def __str__(self):
        return f"{self.grado}° {self.seccion} - {self.nivel} ({self.anio})"

class Matricula(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.PROTECT)
    aula = models.ForeignKey(Aula, on_delete=models.PROTECT)
    fecha = models.DateTimeField(auto_now_add=True)
    codigo = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.alumno} - {self.aula}"