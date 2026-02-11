from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Tag, Item, ItemDetail, Comment, AuditLog


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category',
            description='A test category'
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, 'Test Category')
        self.assertEqual(str(self.category), 'Test Category')

    def test_category_slug_unique(self):
        with self.assertRaises(Exception):
            Category.objects.create(
                name='Another Category',
                slug='test-category'
            )


class TagModelTest(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name='Python', color='#3776ab')

    def test_tag_creation(self):
        self.assertEqual(self.tag.name, 'Python')
        self.assertEqual(str(self.tag), 'Python')


class ItemModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Tech',
            slug='tech'
        )
        self.item = Item.objects.create(
            title='Test Item',
            slug='test-item',
            content='Test content',
            author=self.user,
            category=self.category,
            status=Item.Status.PUBLISHED,
            priority=Item.Priority.HIGH
        )

    def test_item_creation(self):
        self.assertEqual(self.item.title, 'Test Item')
        self.assertEqual(str(self.item), 'Test Item')
        self.assertEqual(self.item.status, 'published')
        self.assertEqual(self.item.priority, 3)

    def test_item_author_relationship(self):
        self.assertEqual(self.item.author, self.user)
        self.assertIn(self.item, self.user.items.all())

    def test_item_category_relationship(self):
        self.assertEqual(self.item.category, self.category)
        self.assertIn(self.item, self.category.items.all())


class ItemDetailModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.item = Item.objects.create(
            title='Test Item',
            slug='test-item',
            content='Test content',
            author=self.user
        )
        self.detail = ItemDetail.objects.create(
            item=self.item,
            specifications={'color': 'blue', 'size': 'large'},
            notes='Some notes'
        )

    def test_item_detail_creation(self):
        self.assertEqual(self.detail.item, self.item)
        self.assertEqual(self.detail.specifications['color'], 'blue')

    def test_one_to_one_relationship(self):
        self.assertEqual(self.item.detail, self.detail)


class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.item = Item.objects.create(
            title='Test Item',
            slug='test-item',
            content='Test content',
            author=self.user
        )
        self.comment = Comment.objects.create(
            item=self.item,
            author=self.user,
            content='Great item!'
        )

    def test_comment_creation(self):
        self.assertEqual(self.comment.content, 'Great item!')
        self.assertFalse(self.comment.is_approved)

    def test_comment_reply(self):
        reply = Comment.objects.create(
            item=self.item,
            author=self.user,
            content='Thank you!',
            parent=self.comment
        )
        self.assertEqual(reply.parent, self.comment)
        self.assertIn(reply, self.comment.replies.all())


class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Tech',
            slug='tech'
        )
        self.item = Item.objects.create(
            title='Test Item',
            slug='test-item',
            content='Test content',
            author=self.user,
            category=self.category,
            status=Item.Status.PUBLISHED
        )

    def test_home_view(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)

    def test_item_list_view(self):
        response = self.client.get(reverse('core:item_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Item')

    def test_item_detail_view(self):
        response = self.client.get(
            reverse('core:item_detail', kwargs={'slug': 'test-item'})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Item')

    def test_category_list_view(self):
        response = self.client.get(reverse('core:category_list'))
        self.assertEqual(response.status_code, 200)

    def test_api_stats(self):
        response = self.client.get(reverse('core:api_stats'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')




