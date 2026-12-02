from rest_framework import serializers
from .models import Usuario, Libro

class RegistroUsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = Usuario
        fields = ('id', 'rut', 'nombre', 'email', 'password')

    def validate_rut(self, value):
        rut_limpio = value.upper().replace('.', '').strip()
        if '-' not in rut_limpio:
            raise serializers.ValidationError("El RUT debe incluir guion (ej: 12345678-9).")
        return rut_limpio

    def create(self, validated_data):
        return Usuario.objects.create_user(
            rut=validated_data['rut'],
            nombre=validated_data['nombre'],
            email=validated_data['email'],
            password=validated_data['password']
        )

class LibroSerializer(serializers.ModelSerializer):
    subido_por_nombre = serializers.ReadOnlyField(source='subido_por.nombre')

    class Meta:
        model = Libro
        fields = ('id', 'titulo', 'autor', 'descripcion', 'archivo_pdf', 'subido_por_nombre', 'fecha_subida')
        read_only_fields = ('subido_por_nombre', 'fecha_subida')