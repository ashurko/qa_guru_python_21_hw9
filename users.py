
class User:
    def __init__(self, firstName, lastName, email, gender, phoneNumber, birthdayDay, birthdayMonth, birthdayYear, subjects, hobbies, picture, address, state, city):
        self.first_name = firstName
        self.last_name = lastName
        self.e_mail = email
        self.genders = gender
        self.phone_number = phoneNumber
        self.birthday_day = birthdayDay
        self.birthday_month = birthdayMonth
        self.birthday_year = birthdayYear
        self.subject = subjects
        self.hobby = hobbies
        self.uploaded_picture = picture
        self.full_address = address
        self.state = state
        self.city = city

