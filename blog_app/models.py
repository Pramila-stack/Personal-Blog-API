from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=256)
    content = models.TextField()
    author = models.ForeignKey("auth.User",on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.title
    
#published_at => no data => null bascha
#published_at => data xa => datetime bascha => null xaina

    
#1 - 1 relationship
#1 user can have only 1 profile => 1
#1 profile is asscociated to only 1 user => 1
#One to one field() => Any model

#1 - M relationship
#1 user can add M post => M
#1 post is asscociated to only 1 user => 1
#In django use ForeignKey() => Use in many side model

#M - M relationship
#1 student can learn from  M teachers => M
#1 student can teach M students => 1
#ManyToManyField() => Any place

