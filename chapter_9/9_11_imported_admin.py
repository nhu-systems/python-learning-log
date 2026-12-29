from admin import Admin

admin = Admin('marie','curie', 'paris', 'science', ['can add post', 'can delete post', 'can ban user'])
admin.privileges.show_privileges()
admin.describe_user()
admin.greet_user()