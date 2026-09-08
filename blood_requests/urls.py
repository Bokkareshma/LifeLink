from django.urls import path

from . import views


urlpatterns = [

    # Create blood request
    path(
        'create/',
        views.create_blood_request,
        name='create_blood_request'
    ),

    # Patient/Hospital's blood requests
    path(
        'my-requests/',
        views.my_blood_requests,
        name='my_blood_requests'
    ),

    # Individual blood request details
    path(
        'request/<int:request_id>/',
        views.request_detail,
        name='request_detail'
    ),

    # Donor alerts
    path(
        'donor-alerts/',
        views.donor_alerts,
        name='donor_alerts'
    ),

    # Approve blood request
    path(
        'approve/<int:request_id>/',
        views.approve_request,
        name='approve_request'
    ),

    # Donor accepts alert
    path(
        'alert/<int:alert_id>/respond/ACCEPTED/',
        views.respond_to_alert,
        {
            'response': 'ACCEPTED'
        },
        name='accept_alert'
    ),

    # Donor declines alert
    path(
        'alert/<int:alert_id>/respond/DECLINED/',
        views.respond_to_alert,
        {
            'response': 'DECLINED'
        },
        name='decline_alert'
    ),
]