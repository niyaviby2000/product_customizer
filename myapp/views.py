# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from rest_framework.parsers import MultiPartParser, FormParser

# from .models import (
#     Product,
#     ProductView,
#     PrintArea,
#     UploadedDesign,
#     RenderedPreview
# )

# from .serializers import (
#     ProductSerializer,
#     ProductViewSerializer,
#     PrintAreaSerializer,
#     UploadedDesignSerializer,
#     RenderedPreviewSerializer
# )


# class ProductViewSet(viewsets.ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer


# class ProductImageViewSet(viewsets.ModelViewSet):
#     queryset = ProductView.objects.all()
#     serializer_class = ProductViewSerializer
#     parser_classes = [MultiPartParser, FormParser]


# class PrintAreaViewSet(viewsets.ModelViewSet):
#     queryset = PrintArea.objects.all()
#     serializer_class = PrintAreaSerializer


# class UploadedDesignViewSet(viewsets.ModelViewSet):
#     queryset = UploadedDesign.objects.all()
#     serializer_class = UploadedDesignSerializer
#     parser_classes = [MultiPartParser, FormParser]

#     def perform_create(self, serializer):
#         serializer.save(user=self.request.user)


# class RenderedPreviewViewSet(viewsets.ModelViewSet):
#     queryset = RenderedPreview.objects.all()
#     serializer_class = RenderedPreviewSerializer

#     def create(self, request, *args, **kwargs):

#         serializer = self.get_serializer(data=request.data)

#         serializer.is_valid(raise_exception=True)

#         serializer.save(
#             user=request.user,
#             status="pending"
#         )

#         return Response(
#             {
#                 "message": "Rendering request submitted successfully.",
#                 "data": serializer.data
#             },
#             status=status.HTTP_201_CREATED
#         )