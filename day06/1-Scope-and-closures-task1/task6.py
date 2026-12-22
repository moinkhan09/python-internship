def make_validator(min_value):

    def validate(number):
        return number >= min_value

    return validate


adult_validator = make_validator(18)
score_validator = make_validator(50)

print(adult_validator(20))
print(adult_validator(15))

print(score_validator(60))
print(score_validator(40))
