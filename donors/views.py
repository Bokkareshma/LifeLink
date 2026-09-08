from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import DonorProfileForm, DonorSearchForm
from .models import DonorProfile


@login_required
def donor_profile(request):

    if request.user.role != 'DONOR':
        messages.error(
            request,
            'Only donors can access this page.'
        )
        return redirect('dashboard')

    try:
        profile = request.user.donor_profile
    except DonorProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':

        form = DonorProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            donor_profile = form.save(commit=False)
            donor_profile.user = request.user
            donor_profile.save()

            messages.success(
                request,
                'Donor profile saved successfully.'
            )

            return redirect('donor_profile')

    else:

        form = DonorProfileForm(
            instance=profile
        )

    return render(
        request,
        'donors/profile.html',
        {
            'form': form,
            'profile': profile,
        }
    )
@login_required
def donor_search(request):

    if request.user.role not in ['PATIENT', 'HOSPITAL']:

        messages.error(
            request,
            'Only patients and hospitals can search for donors.'
        )

        return redirect('dashboard')

    form = DonorSearchForm(request.GET or None)

    donors = DonorProfile.objects.select_related(
        'user'
    ).all()

    if form.is_valid():

        blood_group = form.cleaned_data.get(
            'blood_group'
        )

        city = form.cleaned_data.get(
            'city'
        )

        available_only = form.cleaned_data.get(
            'available_only'
        )

        if blood_group:

            donors = donors.filter(
                blood_group=blood_group
            )

        if city:

            donors = donors.filter(
                user__city__iexact=city.strip()
            )

        if available_only:

            donors = donors.filter(
                availability=True
            )

    else:

        donors = donors.filter(
            availability=True
        )

    donors = donors.order_by(
        'user__city',
        'user__username'
    )

    return render(
        request,
        'donors/search.html',
        {
            'form': form,
            'donors': donors,
        }
    )