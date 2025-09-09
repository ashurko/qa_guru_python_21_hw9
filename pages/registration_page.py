import os

from selene import browser, have, be, by


class RegistrationPage:
    def open(self):
        browser.open('/automation-practice-form')
        browser.execute_script('window.scrollBy(0, 500)')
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

    #def pick_gender(self):
     #   browser.all('[name=gender]').element_by(have.value('Male')).element('..').click()
     #   return self

    def pick_gender(self, value):
        browser.element('#genterWrapper').element(by.text(value)).click()
        return self

    def fill_phone_number(self, value):
        browser.element('[id="userNumber"]').type(value)
        return self

    def fill_birthday (self, month, year, day):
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

    #def upload_picture(self):
      #  browser.element('#uploadPicture').send_keys(os.path.abspath('pages/test_file.txt'))
     #   return self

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