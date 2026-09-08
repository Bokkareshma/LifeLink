from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .forms import BloodRequestForm
from .models import BloodRequest, DonorAlert
from donors.models import DonorProfile


@login_required
def create_blood_request(request):

    # Only patients and hospitals can create blood requests
    if request.user.role not in ['PATIENT', 'HOSPITAL']:

        messages.error(
            request,
            'Only patients and hospitals can request blood.'
        )

        return redirect('dashboard')

    if request.method == 'POST':

        form = BloodRequestForm(request.POST)

        if form.is_valid():

            blood_request = form.save(commit=False)

            blood_request.requester = request.user

            # New requests always start as PENDING
            blood_request.status = 'PENDING'

            blood_request.save()

            messages.success(
                request,
                'Blood request submitted successfully. Waiting for approval.'
            )

            return redirect('my_blood_requests')

    else:

        form = BloodRequestForm()

    return render(
        request,
        'blood_requests/create_request.html',
        {
            'form': form
        }
    )


@login_required
def my_blood_requests(request):

    requests = BloodRequest.objects.filter(
        requester=request.user
    ).order_by('-created_at')

    return render(
        request,
        'blood_requests/my_requests.html',
        {
            'requests': requests
        }
    )


@login_required
def request_detail(request, request_id):

    # Get only the request belonging to the logged-in user
    blood_request = get_object_or_404(
        BloodRequest,
        id=request_id,
        requester=request.user
    )

    # Get donor alerts related to this request
    donor_alerts = DonorAlert.objects.filter(
        blood_request=blood_request
    ).select_related(
        'donor',
        'donor__user'
    ).order_by('-created_at')

    return render(
        request,
        'blood_requests/request_detail.html',
        {
            'blood_request': blood_request,
            'donor_alerts': donor_alerts
        }
    )


@login_required
def donor_alerts(request):

    # Only donors can see donor alerts
    if request.user.role != 'DONOR':

        messages.error(
            request,
            'Only donors can access emergency alerts.'
        )

        return redirect('dashboard')

    alerts = DonorAlert.objects.filter(
        donor__user=request.user
    ).select_related(
        'blood_request',
        'donor',
        'blood_request__requester'
    ).order_by('-created_at')

    return render(
        request,
        'blood_requests/donor_alerts.html',
        {
            'alerts': alerts
        }
    )


def match_donors(blood_request):

    """
    Find donors matching:
    1. Blood group
    2. Availability
    3. City

    Create one DonorAlert for every matching donor.
    """

    donors = DonorProfile.objects.filter(
        blood_group=blood_request.blood_group,
        availability=True
    ).select_related('user')

    matched_count = 0

    request_city = blood_request.city.strip().lower()

    for donor in donors:

        donor_city = donor.user.city.strip().lower()

        if donor_city == request_city:

            # Prevent duplicate alerts
            alert, created = DonorAlert.objects.get_or_create(
                blood_request=blood_request,
                donor=donor,
                defaults={
                    'status': 'SENT'
                }
            )

            if created:
                matched_count += 1

    return matched_count


@login_required
def approve_request(request, request_id):

    # Only staff/admin can approve
    if not request.user.is_staff:

        messages.error(
            request,
            'You are not authorized to approve requests.'
        )

        return redirect('dashboard')

    blood_request = get_object_or_404(
        BloodRequest,
        id=request_id
    )

    if blood_request.status == 'PENDING':

        # Approve request
        blood_request.status = 'APPROVED'
        blood_request.save()

        # Find matching donors and send alerts
        matched_count = match_donors(
            blood_request
        )

        if matched_count > 0:

            messages.success(
                request,
                f'Request approved. {matched_count} matching donor(s) notified.'
            )

        else:

            messages.warning(
                request,
                'Request approved, but no matching donors were found.'
            )

    else:

        messages.info(
            request,
            'This request has already been processed.'
        )

    return redirect('dashboard')


@login_required
def respond_to_alert(request, alert_id, response):

    # Only donors can respond
    if request.user.role != 'DONOR':

        messages.error(
            request,
            'Only donors can respond to alerts.'
        )

        return redirect('dashboard')

    alert = get_object_or_404(
        DonorAlert,
        id=alert_id,
        donor__user=request.user
    )

    # Only POST requests should change alert status
    if request.method != 'POST':

        return redirect('donor_alerts')

    if response == 'ACCEPTED':

        alert.status = 'ACCEPTED'

        alert.responded_at = timezone.now()

        alert.save()

        messages.success(
            request,
            'Thank you! You accepted the blood request.'
        )

    elif response == 'DECLINED':

        alert.status = 'DECLINED'

        alert.responded_at = timezone.now()

        alert.save()

        messages.info(
            request,
            'You declined this blood request.'
        )

    else:

        messages.error(
            request,
            'Invalid response.'
        )

    return redirect('donor_alerts')