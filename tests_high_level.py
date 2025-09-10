from pages.registration_page import RegistrationPage
from users import User

def test_fill_form():

    user1 = User(
        'Anton',
        'Shurko',
        'antonshurko@gmail.com',
        'Male',
        '9159379992',
        '22',
        'November',
        '1995',
        'English',
        'Sports',
        'test_file.txt',
        'Some address',
        'NCR',
        'Delhi'
    )

    (RegistrationPage()
    .open('https://demoqa.com/automation-practice-form')
    .register(user1)
    .submit_button()
    .should_have_registered_user(user1))
