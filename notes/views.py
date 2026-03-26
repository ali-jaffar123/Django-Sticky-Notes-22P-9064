from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate
from .models import Note
from .forms import NoteForm

# 1. Notes ki list dikhane ke liye view
@login_required
def note_list(request):
    # .order_by('-created_at') lagane se naye notes sab se pehle ayenge
    # Minus (-) ka matlab hai 'Descending order'
    notes = Note.objects.filter(owner=request.user).order_by('-created_at')
    
    return render(request, 'notes/note_list.html', {'notes': notes})

# 2. Naya note banane ke liye view
@login_required
def note_create(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user # Owner ko current user set karna zaroori hai
            note.save()
            return redirect('note_list')
    else:
        form = NoteForm()
    return render(request, 'notes/note_form.html', {'form': form})

# 3. Note edit karne ke liye view
@login_required
def note_edit(request, id):
    note = get_object_or_404(Note, id=id, owner=request.user)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/note_form.html', {'form': form})

# 4. Note delete karne ke liye view
@login_required
def note_delete(request, id):
    note = get_object_or_404(Note, id=id, owner=request.user)
    if request.method == "POST":
        note.delete()
        return redirect('note_list')
    return render(request, 'notes/note_confirm_delete.html', {'note': note})


def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            login(request, user) 
            
            return redirect('note_list') 
    else:
        form = UserCreationForm()
    return render(request, 'notes/register.html', {'form': form})