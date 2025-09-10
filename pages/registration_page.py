import os

from selene import browser, have, be, by


class RegistrationPage:
    def __init__(self):
        self.first_name = browser.element('[id="firstName"]')
        self.last_name = browser.element('[id="lastName"]')
        self.user_email = browser.element('[id="userEmail"]')
        self.user_gender = browser.element('#genterWrapper')
        self.user_number = browser.element('#userNumber')
        self.month_of_birth = browser.all('.react-datepicker__month-select option')
        self.year_of_birth = browser.all('.react-datepicker__year-select option')
        self.date_of_birth = browser.element('[id = "dateOfBirthInput"]')
        self.subject_input = browser.element('#subjectsInput')
        self.user_hobby = browser.element('#hobbiesWrapper')
        self.user_picture = browser.element('[id="uploadPicture"]')
        self.user_address = browser.element('[id="currentAddress"]')
        self.user_state = browser.element('#state input')
        self.user_city = browser.element('#city input')

    def register(self, user):
        (self
         .fill_first_name(user.first_name)
         .fill_last_name(user.last_name)
         .fill_email(user.e_mail)
         .pick_gender(user.genders)
         .fill_phone_number(user.phone_number)
         .fill_birthday(user.birthday_month, user.birthday_year, user.birthday_day)
         .fill_subjects(user.subject)
         .pick_hobby(user.hobby)
         .upload_picture(user.uploaded_picture)
         .fill_address(user.full_address)
         .choose_location(user.state, user.city)
         )
        return self

    def should_have_registered_user(self, user):
        (browser.all('tbody tr td:nth-child(2)')
        .should(have.exact_texts(
            user.first_name + ' ' + user.last_name,
            user.e_mail,
            user.genders,
            user.phone_number,
            user.birthday_day + ' ' + user.birthday_month + ',' + user.birthday_year,
            user.subject,
            user.hobby,
            user.uploaded_picture,
            user.full_address,
            user.state + ' ' + user.city
        )))
        return self


    def open(self, url):
        browser.open(url)
        browser.execute_script('window.scrollBy(0, 400)')
        return self

    def fill_first_name(self, value):
        browser.element('[id="firstName"]').type(value)
        return self

    def fill_last_name(self, value):
        browser.element('[id="lastName"]').type(value)
        return self

    def fill_email(self, value):
        browser.element('[id="userEmail"]').type(value)
        return self

    def pick_gender(self, value):
        browser.element('#genterWrapper').element(by.text(value)).click()
        return self

    def fill_phone_number(self, value):
        browser.element('[id="userNumber"]').type(value)
        return self

    def fill_birthday(self, month, year, day):
        browser.element('#dateOfBirthInput').click()
        browser.all('.react-datepicker__month-select option').element_by(have.exact_text(month)).click()
        browser.all('.react-datepicker__year-select option').element_by(have.exact_text(year)).click()
        browser.element(f'.react-datepicker__day--0{day}').click()
        return self

    def fill_subjects(self, value):
        browser.element('#subjectsInput').type(value).press_enter()
        return self

    def pick_hobby(self, value):
        browser.element('#hobbiesWrapper').element(by.text(value)).click()
        return self

    def upload_picture(self, value):
        file_path = os.path.join(os.path.dirname(__file__), 'test_file.txt')
        browser.element('#uploadPicture').send_keys(file_path)
        return self

    def fill_address(self, value):
        browser.element('#currentAddress').type('Some address')
        return self

    def choose_location(self, state, city):
        browser.element('#state input').type(state).press_enter()
        browser.element('#city input').type(city).press_enter()
        return self

    def submit_button(self):
        browser.element('#submit').click()
        return self

    def should_have_registered_user_with(self,
                                         full_name,
                                         email,
                                         gender,
                                         phone_number,
                                         birthday,
                                         subjects,
                                         hobby,
                                         picture_name,
                                         address,
                                         location):
        (browser.all('tbody tr td:nth-child(2)')
        .should(have.exact_texts(
            full_name,
            email,
            gender,
            phone_number,
            birthday,
            subjects,
            hobby,
            picture_name,
            address,
            location
        )))
        return self