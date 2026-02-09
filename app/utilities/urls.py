from rest_framework.routers import DefaultRouter
from app.utilities.views import CollateralViewSet, ConditionViewSet, DocumentViewSet, PagesViewSet, BranchesViewSet

router = DefaultRouter()

router.register(r"document", DocumentViewSet, basename="document")
router.register(r"collateral", CollateralViewSet, basename="collateral")
router.register(r"condition", ConditionViewSet, basename="condition")
router.register(r"page", PagesViewSet, basename="page")
router.register(r"branch", BranchesViewSet, basename="branch")

urlpatterns = router.urls
