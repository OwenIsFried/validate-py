from validate import Validate    # The code to test
import unittest   # The test framework

class Test_TestValidate(unittest.TestCase):

    def test_zip_happy(self):
        #HAPPY PATH
        self.assertTrue(Validate.zip("17701"))

    def test_zip_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            self.assertFalse(Validate.zip(str(line)))

    def test_minor_happy(self):
        #HAPPY PATH
        good_vals = [1, 2, 10]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.minor(val))

    def test_minor_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")

            if line == "1" or line == "0":
                continue
            self.assertFalse(Validate.minor(line))

    def test_email_happy(self):
        #HAPPY PATH
        good_vals = ["owen@gmail.com", "chicken@hotmail.com", "google@wowzers.com"]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.email(val))

    def test_lat_happy(self):
        #HAPPY PATH
        good_vals = [-23.547, 48.129, 89.002]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.is_lat(val))

    def test_lat_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")

            try:
                line = float(line)
            except Exception as e:
                return False
            
            self.assertFalse(Validate.is_lat(line))

    def test_lng_happy(self):
        #HAPPY PATH
        good_vals = [-122.419, 73, 179.892]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.is_lng(val))

    def test_lng_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            
            try:
                line = float(line)
            except Exception as e:
                continue

            if line >= -180 and line <= 180:
                self.assertTrue(Validate.is_lng(line))
            else:
                self.assertFalse(Validate.is_lng(line))

    def test_is_domain_happy(self):
        #HAPPY PATH
        good_vals = ["chicken.com", "owenisfried.com", "wowzers.net"]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.is_domain(val))

    def test_is_domain_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            
            self.assertFalse(Validate.is_domain(line))

    def test_is_url_happy(self):
        #HAPPY PATH
        good_vals = ["https://chicken.com", "https://owenisfried.com", "http://wowzers.net"]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.is_url(val))

    def test_is_url_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            
            self.assertFalse(Validate.is_url(line))

    def test_grade_happy(self):
        #HAPPY PATH
        good_vals = [23, 72, 100]

        for val in good_vals:
            print(f"Testing:  {val}")
            self.assertTrue(Validate.grade(val))

    def test_grade_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            
            self.assertFalse(Validate.grade(line))

if __name__ == '__main__':
    unittest.main()