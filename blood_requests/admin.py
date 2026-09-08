from django.contrib import admin

from .models import BloodRequest, DonorAlert
from .views import match_donors


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'requester',
        'blood_group',
        'units_required',
        'hospital_name',
        'city',
        'urgency',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'urgency',
        'blood_group',
        'city',
    )

    search_fields = (
        'requester__username',
        'hospital_name',
        'city',
    )

    ordering = ('-created_at',)

    def save_model(self, request, obj, form, change):

        old_status = None

        if change:
            old_obj = BloodRequest.objects.get(pk=obj.pk)
            old_status = old_obj.status

        super().save_model(
            request,
            obj,
            form,
            change
        )

        if (
            obj.status == 'APPROVED'
            and old_status != 'APPROVED'
        ):

            matched_count = match_donors(obj)

            self.message_user(
                request,
                f'{matched_count} matching donor(s) notified.'
            )


@admin.register(DonorAlert)
class DonorAlertAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'blood_request',
        'donor',
        'status',
        'created_at',
        'responded_at',
    )

    list_filter = (
        'status',
    )

    search_fields = (
        'donor__user__username',
        'blood_request__hospital_name',
        'blood_request__city',
    )

    ordering = ('-created_at',)