
from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm

def home(request):
    notes = Note.objects.all()
    return render(request, 'notes/home.html', {'notes': notes})

def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm()

    return render(request, 'notes/add_note.html', {'form': form})
def edit_note(request, id):
    note = Note.objects.get(id=id)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/edit_note.html', {'form': form})


def delete_note(request, id):
    note = Note.objects.get(id=id)
    note.delete()
    return redirect('home')