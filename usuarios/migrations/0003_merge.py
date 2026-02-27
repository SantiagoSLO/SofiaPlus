from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('usuarios', '0002_alter_usuario_foto'),
        ('usuarios', '0002_fix_biografia_and_foto'),
    ]

    operations = [
        # Merge migration: no operations required, resolves multiple leaf nodes
    ]
