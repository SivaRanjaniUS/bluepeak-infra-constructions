from django.contrib import admin
from .models import Consultation


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'phone',
        'project_type',
        'location',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'project_type',
        'location',
        'created_at',
    )

    search_fields = (
        'name',
        'phone',
    )

    list_editable = ('status',)

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)