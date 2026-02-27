from django.db import migrations


def forwards(apps, schema_editor):
    """Rename accented column to `biografia` or add the column if missing."""
    from django.db import connection

    table = 'usuarios_perfil'
    # Check if 'biografia' exists
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=%s AND COLUMN_NAME=%s",
            [table, 'biografia']
        )
        has_biografia = cursor.fetchone()[0] > 0

        if not has_biografia:
            # If accented column exists, rename it
            cursor.execute(
                "SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=%s AND COLUMN_NAME=%s",
                [table, 'biografía']
            )
            has_accent = cursor.fetchone()[0] > 0

            if has_accent:
                # Rename accented column to biografia preserving type TEXT
                cursor.execute(f"ALTER TABLE {table} CHANGE `biografía` biografia TEXT")
            else:
                # Add the column if none exist
                cursor.execute(f"ALTER TABLE {table} ADD COLUMN biografia TEXT")


def reverse(apps, schema_editor):
    # No-op reverse (safe)
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('usuarios', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(forwards, reverse),
    ]
