from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import FileExtensionValidator

class UsuarioManager(BaseUserManager):
    def create_user(self, rut, nombre, email, password=None):
        if not rut:
            raise ValueError('El usuario debe tener un RUT válido')
        rut = rut.upper().replace('.', '').strip()
        user = self.model(
            rut=rut,
            nombre=nombre,
            email=self.normalize_email(email),
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, rut, nombre, email, password=None):
        user = self.create_user(rut, nombre, email, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user

class Usuario(AbstractBaseUser, PermissionsMixin):
    rut = models.CharField(max_length=12, unique=True, verbose_name='RUT')
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    objects = UsuarioManager()

    USERNAME_FIELD = 'rut'
    REQUIRED_FIELDS = ['nombre', 'email']

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Libro(models.Model):
    titulo = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True)
    archivo_pdf = models.FileField(
        upload_to='libros_pdf/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    subido_por = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='libros')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo