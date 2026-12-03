from types import SimpleNamespace
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from apps.admin_dashboard.views import AdminProductSerializer


class AdminProductImageUploadTests(SimpleTestCase):
    def test_uploaded_main_image_is_saved_as_storage_url(self):
        image = SimpleUploadedFile(
            "acer.jpg",
            b"test image contents",
            content_type="image/jpeg",
        )
        request = SimpleNamespace(FILES={"main_image": image}, data={})
        serializer = AdminProductSerializer(context={"request": request})

        with patch(
            "apps.admin_dashboard.views.default_storage.save",
            return_value="products/acer.jpg",
        ) as save_mock:
            with patch(
                "apps.admin_dashboard.views.default_storage.url",
                return_value="https://res.cloudinary.com/demo/image/upload/acer.jpg",
            ) as url_mock:
                result = serializer._apply_main_image_from_request({})

        save_mock.assert_called_once_with("products/acer.jpg", image)
        url_mock.assert_called_once_with("products/acer.jpg")
        self.assertEqual(
            result["main_image"],
            "https://res.cloudinary.com/demo/image/upload/acer.jpg",
        )
