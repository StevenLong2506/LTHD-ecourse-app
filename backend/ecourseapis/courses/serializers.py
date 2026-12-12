from rest_framework import serializers

from courses.models import *


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'subject', 'created_at', 'updated_at', 'category', 'image']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['category'] = CategorySerializer(instance.category).data
        if instance.image:
            data['image'] = instance.image.url
        return data


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'subject', 'created_at', 'updated_at', 'image']


class LessonDetailSerializer(LessonSerializer):
    class Meta:
        model = LessonSerializer.Meta.model
        fields = LessonSerializer.Meta.fields + ['content', 'tags']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['tags'] = TagSerializer(instance.tags, many=True).data
        if instance.image:
            data['image'] = instance.image.url

        request = self.context.get('request')
        if request and request.user and request.user.is_authenticated:
            data['liked'] = instance.like_set.filter(active=True).exists()
        return data


class SimpleUserInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', ]


class UserSerializer(SimpleUserInfoSerializer):
    class Meta:
        model = SimpleUserInfoSerializer.Meta.model
        fields = SimpleUserInfoSerializer.Meta.fields + ['username', 'password', 'avatar']

        extra_kwargs = {
            'password': {
                'write_only': True,
            }
        }

    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError('Mật khẩu phải có ít nhất 6 kí tự')
        return value

    def create(self, validated_data):
        user = User(**validated_data)
        user.set_password(user.password)
        user.save()
        return user

    def to_representation(self, instance):
        data = super().to_representation(instance)
        if instance.avatar:
            data['avatar'] = instance.avatar.url
        return data

class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', ]

    def validate_first_name(self, value):
        if not value and not value.strip():
            raise serializers.ValidationError('Tên không được bỏ trống')
        return value

    def validate_last_name(self, value):
        if not value and not value.strip():
            raise serializers.ValidationError('Họ không được bỏ trống')
        return value

    def validate(self, attrs):
        fn = attrs.get('first_name', self.instance.first_name)
        ln = attrs.get('last_name', self.instance.last_name)
        if fn.strip().lower() == ln.strip().lower():
            raise serializers.ValidationError({
                'last_name': 'First name và last name không được trùng nhau'
            })
        return attrs


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'content', 'created_at', 'user', 'lesson']
        extra_kwargs = {
            'lesson': {
                'write_only': True
            }
        }
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['user'] = SimpleUserInfoSerializer(instance.user).data
        return data
