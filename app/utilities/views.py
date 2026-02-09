from rest_framework import viewsets, status
from rest_framework.response import Response
from app.models.models import Document, Collateral, Conditions, Pages, Branches
from app.utilities.document.serializers.read import DocumentReadSerializer
from app.utilities.document.serializers.write import DocumentWriteSerializer
from app.utilities.collateral.serializers.read import CollateralReadSerializer
from app.utilities.collateral.serializers.write import CollateralWriteSerializer
from app.utilities.conditions.serializers.read import ConditionReadSerializer
from app.utilities.conditions.serializers.write import ConditionWriteSerializer
from app.utilities.pages.serializers.read import PagesReadSerializer
from app.utilities.pages.serializers.write import PagesWriteSerializer
from app.utilities.branch.serializers.read import BranchesReadSerializer
from app.utilities.branch.serializers.write import BranchesWriteSerializer

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().prefetch_related(
        "documenttranslation_set",
        "documenttranslation_set__language"
    )

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return DocumentReadSerializer
        return DocumentWriteSerializer

    def create(self, request, *args, **kwargs):
        write_serializer = DocumentWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = DocumentReadSerializer(instance)
        headers = self.get_success_headers(read_serializer.data)
        
        return Response(
            read_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        write_serializer = DocumentWriteSerializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = DocumentReadSerializer(instance)
        return Response(read_serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        read_serializer = DocumentReadSerializer(instance)
        data = read_serializer.data
        
        instance.delete()
        
        return Response(
            {
                "message": "Document амжилттай устгагдлаа",
                "deleted_data": data
            },
            status=status.HTTP_200_OK
        )
    
class CollateralViewSet(viewsets.ModelViewSet):
    queryset = Collateral.objects.all().prefetch_related(
        "collateraltranslation_set",
        "collateraltranslation_set__language"
    )

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return CollateralReadSerializer
        return CollateralWriteSerializer

    def create(self, request, *args, **kwargs):
        write_serializer = CollateralWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = CollateralReadSerializer(instance)
        headers = self.get_success_headers(read_serializer.data)
        
        return Response(
            read_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        write_serializer = CollateralWriteSerializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = CollateralReadSerializer(instance)
        return Response(read_serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        read_serializer = CollateralReadSerializer(instance)
        data = read_serializer.data
        
        instance.delete()
        
        return Response(
            {
                "message": "Collateral амжилттай устгагдлаа",
                "deleted_data": data
            },
            status=status.HTTP_200_OK
        )
    
class ConditionViewSet(viewsets.ModelViewSet):
    queryset = Conditions.objects.all().prefetch_related(
        "conditiontranslations_set",
        "conditiontranslations_set__language"
    )

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return ConditionReadSerializer
        return ConditionWriteSerializer

    def create(self, request, *args, **kwargs):
        write_serializer = ConditionWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = ConditionReadSerializer(instance)
        headers = self.get_success_headers(read_serializer.data)
        
        return Response(
            read_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        write_serializer = ConditionWriteSerializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = ConditionReadSerializer(instance)
        return Response(read_serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        read_serializer = ConditionReadSerializer(instance)
        data = read_serializer.data
        
        instance.delete()
        
        return Response(
            {
                "message": "Condition амжилттай устгагдлаа",
                "deleted_data": data
            },
            status=status.HTTP_200_OK
        )
    

class PagesViewSet(viewsets.ModelViewSet):
    queryset = Pages.objects.all().prefetch_related(
        "pagetitletranslations_set",
        "pagetitletranslations_set__language",
        "pagedescriptiontranslations_set",
        "pagedescriptiontranslations_set__language"
    )

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return PagesReadSerializer
        return PagesWriteSerializer
    
    def create(self, request, *args, **kwargs):
        write_serializer = PagesWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = PagesReadSerializer(instance)
        headers = self.get_success_headers(read_serializer.data)
        
        return Response(
            read_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        write_serializer = PagesWriteSerializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = PagesReadSerializer(instance)
        return Response(read_serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        read_serializer = PagesReadSerializer(instance)
        data = read_serializer.data
        
        instance.delete()
        
        return Response(
            {
                "message": "Page амжилттай устгагдлаа",
                "deleted_data": data
            },
            status=status.HTTP_200_OK
        )
    
class BranchesViewSet(viewsets.ModelViewSet):
    queryset = Branches.objects.all().prefetch_related(
        "branchphone_set"
    )

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return BranchesReadSerializer
        return BranchesWriteSerializer

    def create(self, request, *args, **kwargs):
        write_serializer = BranchesWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = BranchesReadSerializer(instance)
        headers = self.get_success_headers(read_serializer.data)
        
        return Response(
            read_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        write_serializer = BranchesWriteSerializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        instance = write_serializer.save()
        
        read_serializer = BranchesReadSerializer(instance)
        return Response(read_serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        read_serializer = BranchesReadSerializer(instance)
        data = read_serializer.data
        
        instance.delete()
        
        return Response(
            {
                "message": "Branch амжилттай устгагдлаа",
                "deleted_data": data
            },
            status=status.HTTP_200_OK
        )