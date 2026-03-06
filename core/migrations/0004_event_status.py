# Generated migration for Event status field

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_merge_0002_complete_models_0002_library'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='status',
            field=models.CharField(
                choices=[('active', 'Active'), ('inactive', 'Inactive'), ('cancelled', 'Cancelled')],
                default='active',
                max_length=20,
            ),
        ),
    ]
