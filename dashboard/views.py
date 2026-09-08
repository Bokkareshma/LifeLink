from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.models import User
from donors.models import DonorProfile
from blood_requests.models import BloodRequest, DonorAlert
from inventory.models import BloodInventory


@login_required
def dashboard_view(request):

    # =========================
    # ADMIN DASHBOARD
    # =========================

    if request.user.is_staff or request.user.is_superuser:

        context = {
            'total_users': User.objects.count(),

            'total_donors': DonorProfile.objects.count(),

            'available_donors': DonorProfile.objects.filter(
                availability=True
            ).count(),

            'pending_requests': BloodRequest.objects.filter(
                status='PENDING'
            ).count(),

            'emergency_requests': BloodRequest.objects.filter(
                urgency='EMERGENCY'
            ).count(),

            'accepted_alerts': DonorAlert.objects.filter(
                status='ACCEPTED'
            ).count(),

            'inventory': BloodInventory.objects.all().order_by(
                'blood_group'
            ),
        }

        return render(
            request,
            'dashboard/admin_dashboard.html',
            context
        )


    # =========================
    # DONOR DASHBOARD
    # =========================

    elif request.user.role == 'DONOR':

        my_alerts = DonorAlert.objects.filter(
            donor__user=request.user
        )

        context = {
            'total_alerts': my_alerts.count(),

            'pending_alerts': my_alerts.filter(
                status='SENT'
            ).count(),

            'accepted_alerts': my_alerts.filter(
                status='ACCEPTED'
            ).count(),

            'declined_alerts': my_alerts.filter(
                status='DECLINED'
            ).count(),
        }

        return render(
            request,
            'dashboard/dashboard.html',
            context
        )


    # =========================
    # PATIENT / HOSPITAL
    # =========================

    else:

        my_requests = BloodRequest.objects.filter(
            requester=request.user
        )

        context = {
            'total_requests': my_requests.count(),

            'pending_requests': my_requests.filter(
                status='PENDING'
            ).count(),

            'approved_requests': my_requests.filter(
                status='APPROVED'
            ).count(),

            'emergency_requests': my_requests.filter(
                urgency='EMERGENCY'
            ).count(),
        }

        return render(
            request,
            'dashboard/dashboard.html',
            context
        )