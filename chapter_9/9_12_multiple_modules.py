from user import User
from admin_privileges import Admin

admin = Admin('marie', 'curie', 'paris', 
              'physics', ['can add post', 'can delete post', 'can ban user'])
admin.privileges.show_privileges()
admin.describe_user()