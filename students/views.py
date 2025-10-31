from django.shortcuts import render, redirect, get_object_or_404
from .models import Trainee 
from tracks.models import Track_Unit 
from django.db import IntegrityError 
from django.urls import reverse 

def trainee_index(request): 
    trainees_records = Trainee.objects.all().order_by('full_name') 
    
    return render(request, 'students/trainee_list_view.html', {'trainees_records': trainees_records}) 

def trainee_enrollment(request): 
    available_tracks = Track_Unit.objects.all()
    
    if request.method == 'POST':
        try:
            name_input = request.POST.get('trainee_name_input')
            dob_input = request.POST.get('trainee_dob_input')
            tracks_ids = request.POST.getlist('tracks_selection') 
            photo_file = request.FILES.get('trainee_photo_file')
            
            new_trainee = Trainee.objects.create(
                full_name=name_input,
                trainee_dob=dob_input,
                trainee_photo=photo_file
            )
            
            new_trainee.enrolled_tracks.set(tracks_ids)
            
            return redirect(reverse('trainee_index_route')) 
            
        except IntegrityError:
            error_message = "An error occurred during trainee creation. Check required fields."
            return render(request, 'students/trainee_creation_form.html', {'available_tracks': available_tracks, 'error': error_message})


    return render(request, 'students/trainee_creation_form.html', {'available_tracks': available_tracks})

def trainee_update_record(request, tr_pk): 
    target_trainee = get_object_or_404(Trainee, pk=tr_pk)
    available_tracks = Track_Unit.objects.all()
    
    if request.method == 'POST':
        target_trainee.full_name = request.POST.get('trainee_name_input')
        target_trainee.trainee_dob = request.POST.get('trainee_dob_input')
        tracks_ids = request.POST.getlist('tracks_selection')
        
        if request.FILES.get('trainee_photo_file'):
            target_trainee.trainee_photo = request.FILES['trainee_photo_file']
            
        target_trainee.save()
        
        target_trainee.enrolled_tracks.set(tracks_ids)
        
        return redirect(reverse('trainee_index_route'))

    return render(request, 'students/trainee_update_form.html', {
        'target_trainee': target_trainee, 
        'available_tracks': available_tracks
    })

def trainee_remove(request, tr_pk): 
    trainee_to_delete = get_object_or_404(Trainee, pk=tr_pk)
    trainee_to_delete.delete()
    
    return redirect(reverse('trainee_index_route'))