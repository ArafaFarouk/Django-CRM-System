from django.db import models

# Category
class Category(models.Model):
  name = models.CharField(max_length=200)
  create_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return self.name


class Record(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    category = models.ForeignKey(Category,on_delete=models.CASCADE )
    phone = models.IntegerField()
    tall = models.IntegerField()
    weight = models.IntegerField()
    address = models.CharField(max_length=250)
    create_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.first_name + " " + self.last_name

    class Meta:
        ordering = ["-create_at"]
