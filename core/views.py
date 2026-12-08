from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import *

from .permissions import IsSuperUser

@api_view(["POST"])
def admin_login(request):
    username = request.data.get("username", "").strip()
    password = request.data.get("password", "")

    if not username or not password:
        return Response(
            {"status": False, "error": "Username and password are required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(
        request=request,
        username=username,
        password=password,
    )

    if user is None:
        return Response(
            {"status": False, "error": "Invalid username or password."},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    if not user.is_superuser:
        return Response(
            {
                "status": False,
                "error": "You are not authorized to access the admin panel.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    if not user.is_active:
        return Response(
            {"status": False, "error": "This account is inactive."},
            status=status.HTTP_403_FORBIDDEN,
        )

    token, created = Token.objects.get_or_create(user=user)

    return Response(
        {
            "status": True,
            "message": "Admin login successful.",
            "token": token.key,
            "username": user.username,
            "user": {
                "id": user.id,
                "username": user.username,
                "is_superuser": user.is_superuser,
                "is_staff": user.is_staff,
            },
            "dashboard_url": "/admin_dashboard/",
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
def submit_enquiry(request):
    serializer = ContactSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Your enquiry has been submitted successfully.",
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([IsSuperUser])
def list_contacts(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can view contact enquiries.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    try:
        contacts = Contact.objects.all().order_by("-created_at")
        serializer = ContactSerializer(contacts, many=True)

        return Response(
            {
                "status": True,
                "message": "Contacts fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["POST"])
@permission_classes([IsSuperUser])
def add_kata(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can add katas.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = KatasSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Kata added successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([AllowAny])
def list_katas(request):
    try:
        katas = Katas.objects.all().order_by("-created_at")
        serializer = KatasSerializer(katas, many=True)

        return Response(
            {
                "status": True,
                "message": "Katas fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["PUT"])
@permission_classes([IsSuperUser])
def update_kata(request, pk):
    try:
        kata = Katas.objects.get(id=pk)
    except Katas.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Kata not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = KatasSerializer(
        kata,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Kata updated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {
            "status": False,
            "message": "Failed to update kata.",
            "errors": serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["DELETE"])
@permission_classes([IsSuperUser])
def delete_kata(request, pk):
    try:
        kata = Katas.objects.get(id=pk)
    except Katas.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Kata not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    kata.delete()

    return Response(
        {
            "status": True,
            "message": "Kata deleted successfully."
        },
        status=status.HTTP_200_OK
    )

@api_view(["POST"])
@permission_classes([IsSuperUser])
def add_gallery(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can add galleries.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = GallerySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Gallery added successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([AllowAny])
def list_galleries(request):
    try:
        galleries = Gallery.objects.all().order_by("-created_at")
        serializer = GallerySerializer(galleries, many=True)

        return Response(
            {
                "status": True,
                "message": "Galleries fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["PUT"])
@permission_classes([IsSuperUser])
def update_gallery(request, pk):
    try:
        gallery = Gallery.objects.get(id=pk)
    except Gallery.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Gallery not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = GallerySerializer(
        gallery,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Gallery updated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {
            "status": False,
            "message": "Failed to update gallery.",
            "errors": serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["DELETE"])
@permission_classes([IsSuperUser])
def delete_gallery(request, pk):
    try:
        gallery = Gallery.objects.get(id=pk)
    except Gallery.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Gallery not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    gallery.delete()

    return Response(
        {
            "status": True,
            "message": "Gallery deleted successfully."
        },
        status=status.HTTP_200_OK
    )

@api_view(["POST"])
@permission_classes([IsSuperUser])
def add_affiliation(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can add affiliations.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = AffiliationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Affiliation added successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([AllowAny])
def list_affiliations(request):
    try:
        affiliations = Affiliation.objects.all().order_by("-created_at")
        serializer = AffiliationSerializer(affiliations, many=True)

        return Response(
            {
                "status": True,
                "message": "Affiliations fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["PUT"])
@permission_classes([IsSuperUser])
def update_affiliation(request, pk):
    try:
        affiliation = Affiliation.objects.get(id=pk)
    except Affiliation.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Affiliation not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = AffiliationSerializer(
        affiliation,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Affiliation updated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {
            "status": False,
            "message": "Failed to update affiliation.",
            "errors": serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["DELETE"])
@permission_classes([IsSuperUser])
def delete_affiliation(request, pk):
    try:
        affiliation = Affiliation.objects.get(id=pk)
    except Affiliation.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Affiliation not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    affiliation.delete()

    return Response(
        {
            "status": True,
            "message": "Affiliation deleted successfully."
        },
        status=status.HTTP_200_OK
    )

@api_view(["POST"])
@permission_classes([IsSuperUser])
def add_content(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can add contents.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = ContentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Content added successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([AllowAny])
def list_contents(request):
    try:
        content = AboutUs.objects.all().order_by("-created_at")
        serializer = ContentSerializer(content, many=True)

        return Response(
            {
                "status": True,
                "message": "Content fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["PUT"])
@permission_classes([IsSuperUser])
def update_content(request, pk):
    try:
        content = AboutUs.objects.get(id=pk)
    except AboutUs.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Content not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = ContentSerializer(
        content,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Content updated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {
            "status": False,
            "message": "Failed to update content.",
            "errors": serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["DELETE"])
@permission_classes([IsSuperUser])
def delete_content(request, pk):
    try:
        content = AboutUs.objects.get(id=pk)
    except AboutUs.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Content not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    content.delete()

    return Response(
        {
            "status": True,
            "message": "Content deleted successfully."
        },
        status=status.HTTP_200_OK
    )

@api_view(["POST"])
@permission_classes([IsSuperUser])
def add_member(request):
    if not request.user.is_superuser:
        return Response(
            {
                "status": False,
                "message": "Only admin can add members.",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = AssociateMemberSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Member added successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(
        {
            "status": False,
            "message": "Please correct the errors.",
            "errors": serializer.errors,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["GET"])
@permission_classes([AllowAny])
def list_members(request):
    try:
        content = AssociateMember.objects.all().order_by("-created_at")
        serializer = AssociateMemberSerializer(content, many=True)

        return Response(
            {
                "status": True,
                "message": "Member fetched successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response(
            {
                "status": False,
                "message": str(e),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@api_view(["PUT"])
@permission_classes([IsSuperUser])
def update_member(request, pk):
    try:
        member = AssociateMember.objects.get(id=pk)
    except AssociateMember.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Member not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = AssociateMemberSerializer(
        member,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "status": True,
                "message": "Member updated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        {
            "status": False,
            "message": "Failed to update member.",
            "errors": serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["DELETE"])
@permission_classes([IsSuperUser])
def delete_member(request, pk):
    try:
        member = AssociateMember.objects.get(id=pk)
    except AssociateMember.DoesNotExist:
        return Response(
            {
                "status": False,
                "message": "Member not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    member.delete()

    return Response(
        {
            "status": True,
            "message": "Member deleted successfully."
        },
        status=status.HTTP_200_OK
    )