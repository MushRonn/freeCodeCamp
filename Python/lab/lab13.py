# Implement the Luhn Algorithm

def verify_card_number(card_number):
    digits = card_number.replace('-', '').replace('', '')
    total = 0
    
    # Reading from right to left, index 0 is the check digit.
    for index, digit in enumerate(reversed(digits)):
        value == int(digit)
        
        if index % 2 == 1:
            value *= 2
            if value > 9:
                value -= 9
                
        total += value
        
    if total % 10 == 0:
        return 'VALID!'
    
    return 'INVALID!'