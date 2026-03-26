from django.db import models
from django.contrib.auth.models import User

# Yeh model hamara database table banayega jahan pr sticky notes save honge
class Note(models.Model):
    # note ka title max 200 characters hoskta ha
    title = models.CharField(max_length=200)
    
    # Note ke andar ka text ya body
    content = models.TextField()
    
    # default background color yellow ha
    color = models.CharField(max_length=7, default='#FFFF99')
    
    # note pehli baar banaty waqt time aur date khud save ho jayega
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Jab note ko update krein ge, time khud ba khud badal jayega
    updated_at = models.DateTimeField(auto_now=True)
    
    # Har note kisi aik user ka hoga. Foreign Key se User model link kiya hai
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title