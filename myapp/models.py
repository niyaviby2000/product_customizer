# from django.db import models
# from django.contrib.auth.models import User


# class Product(models.Model):
#     CATEGORY_CHOICES = [
#         ("tshirt", "T-Shirt"),
#         ("hoodie", "Hoodie"),
#         ("cap", "Cap"),
#         ("mug", "Mug"),
#         ("bag", "Bag"),
#     ]

#     name = models.CharField(max_length=100)
#     category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
#     description = models.TextField(blank=True)
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         ordering = ["name"]

#     def __str__(self):
#         return self.name


# class ProductView(models.Model):
#     VIEW_CHOICES = [
#         ("front", "Front"),
#         ("back", "Back"),
#         ("left", "Left"),
#         ("right", "Right"),
#     ]

#     product = models.ForeignKey(
#         Product,
#         on_delete=models.CASCADE,
#         related_name="product_views"
#     )

#     view_name = models.CharField(
#         max_length=20,
#         choices=VIEW_CHOICES
#     )

#     image = models.ImageField(
#         upload_to="products/"
#     )

#     image_width = models.PositiveIntegerField(default=0)
#     image_height = models.PositiveIntegerField(default=0)

#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         unique_together = ("product", "view_name")

#     def __str__(self):
#         return f"{self.product.name} - {self.view_name}"


# class PrintArea(models.Model):
#     product_view = models.OneToOneField(
#         ProductView,
#         on_delete=models.CASCADE,
#         related_name="print_area"
#     )

#     x = models.PositiveIntegerField()
#     y = models.PositiveIntegerField()

#     width = models.PositiveIntegerField()
#     height = models.PositiveIntegerField()

#     rotation = models.FloatField(default=0)

#     def __str__(self):
#         return f"{self.product_view}"


# class UploadedDesign(models.Model):
#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE,
#         related_name="designs"
#     )

#     design = models.ImageField(
#         upload_to="designs/"
#     )

#     uploaded_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.design.name


# class RenderedPreview(models.Model):

#     STATUS_CHOICES = [
#         ("pending", "Pending"),
#         ("processing", "Processing"),
#         ("completed", "Completed"),
#         ("failed", "Failed"),
#     ]

#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE
#     )

#     product_view = models.ForeignKey(
#         ProductView,
#         on_delete=models.CASCADE
#     )

#     design = models.ForeignKey(
#         UploadedDesign,
#         on_delete=models.CASCADE
#     )

#     preview = models.ImageField(
#         upload_to="previews/",
#         blank=True,
#         null=True
#     )

#     status = models.CharField(
#         max_length=20,
#         choices=STATUS_CHOICES,
#         default="pending"
#     )

#     created_at = models.DateTimeField(auto_now_add=True)
#     completed_at = models.DateTimeField(blank=True, null=True)

#     def __str__(self):
#         return f"{self.user.username} - {self.status}"