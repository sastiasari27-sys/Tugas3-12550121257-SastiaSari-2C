class User:
    """A simple attempt to model a user."""

    def __init__(self, first_name, last_name, email, location, login_attempts=0):
        """Initialize first_name, last_name, email and location attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.location = location
        self.login_attempts = login_attempts
    
    def describe_user(self):
        """Describe the user."""
        print(f"\nUser Profile:")
        print(f"  Name: {self.first_name} {self.last_name}")
        print(f"  Email: {self.email}")
        print(f"  Location: {self.location}")
    
    def greet_user(self):
        """Greet the user."""
        print(f"\nWelcome, {self.first_name} {self.last_name}!")

    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f"nilai login bertambah {self.login_attempts}")
    
    def reset_login_attemps(self):
        self.login_attempts = 0 
        print(f"nilai login menjadi {self.login_attempts}")

user1 = User('Nabila', 'Armelia', 'Nsardi@gmail.com', 'Jakarta')
user2 = User('Gibran', 'Syafiq', 'Gbrn@gmail.com', 'Bandung')
user3 = User('Afdal', 'Zikrullah', 'dalzikrullah@gmail.com', 'Surabaya')
user4 = User('Sastia', 'Ayu', 'ayutia@gmail.com', 'Medan')

for u in (user1, user2, user3):
    u.describe_user()
    u.greet_user()

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()

user4.describe_user()
user4.greet_user()

#buat instans dari kelas user dan panggil increment_login_attemps
u.increment_login_attempts()
u.increment_login_attempts()
u.increment_login_attempts()

#cetak nilai login_attempts awal
print (f"nilai login_attempts setelah increment: {u.login_attempts}")

#panggil reset_login_attempts()
u.reset_login_attemps()

#cetak login_attemps lagi untuk memastikan nilainya telah diatur ulang manjadi 0
print (f"nilai login_attempts setelah reset: {u.login_attempts}")




