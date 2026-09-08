from django.contrib import admin

from .models import DonorProfile


@admin.register(DonorProfile)
class DonorProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'blood_group',
        'gender',
        'availability',
        'last_donation_date',
        'created_at',
    )

    list_filter = (
        'blood_group',
        'gender',
        'availability',
    )

    search_fields = (
        'user__username',
        'user__email',
        'user__city',
    )